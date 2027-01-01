use anyhow::{Context, Result, bail, ensure};
use roxmltree::{Document, Node};
use std::{
    collections::{BTreeMap, BTreeSet, VecDeque},
    env, fs,
    path::{Component, Path, PathBuf},
};

type Id = i32;
type Index<'a> = BTreeMap<Id, Node<'a, 'a>>;
const EZ: &str = "data_expansion4/localized/ez/text";

fn child<'a>(n: Node<'a, 'a>, name: &str) -> Option<Node<'a, 'a>> {
    n.children().find(|c| c.has_tag_name(name))
}

fn value<'a>(n: Node<'a, 'a>, name: &str) -> &'a str {
    child(n, name).and_then(|c| c.text()).unwrap_or("").trim()
}

fn parse(xml: &str) -> Result<Document<'_>> {
    Ok(Document::parse(xml.trim_start_matches('\u{feff}'))?)
}

fn index<'a>(doc: &'a Document<'_>, section: &str, tag: &str, key: &str) -> Result<Index<'a>> {
    let mut rows = Index::new();
    let group = child(doc.root_element(), section).with_context(|| format!("Missing {section}"))?;
    for row in group.children().filter(|n| n.has_tag_name(tag)) {
        let id = value(row, key)
            .parse()
            .with_context(|| format!("Bad {key}"))?;
        ensure!(rows.insert(id, row).is_none(), "Duplicate {key} {id}");
    }
    Ok(rows)
}

#[derive(Default)]
struct Graph {
    // Keep containment separate. Bank members are not a sequence of replies.
    links: BTreeMap<Id, Vec<(Id, &'static str)>>,
    back: BTreeMap<Id, Vec<(Id, &'static str)>>,
}

impl Graph {
    fn new(nodes: &Index) -> Result<Self> {
        let mut graph = Self::default();
        for (&id, &n) in nodes {
            for (group, tag) in [("Links", "FlowChartLink"), ("ChildNodeIDs", "int")] {
                let Some(items) = child(n, group) else {
                    continue;
                };
                for item in items.children().filter(|c| c.has_tag_name(tag)) {
                    let (target, kind) = if tag == "int" {
                        (item.text().unwrap_or(""), "member")
                    } else {
                        (
                            value(item, "ToNodeID"),
                            if value(item, "PointsToGhost") == "true" {
                                "ghost"
                            } else {
                                "link"
                            },
                        )
                    };
                    let to = target
                        .parse()
                        .with_context(|| format!("Bad edge from {id}"))?;
                    graph.links.entry(id).or_default().push((to, kind));
                    graph.back.entry(to).or_default().push((id, kind));
                }
            }
        }
        Ok(graph)
    }

    fn window(&self, start: Id, depth: usize) -> Vec<Id> {
        let mut visited = BTreeSet::from([start]);
        let mut queue = VecDeque::from([(start, 0)]);
        let mut result = Vec::new();
        while let Some((id, d)) = queue.pop_front() {
            result.push(id);
            if d == depth {
                continue;
            }
            for map in [&self.back, &self.links] {
                for &(other, _) in map.get(&id).into_iter().flatten() {
                    if visited.insert(other) {
                        queue.push_back((other, d + 1));
                    }
                }
            }
        }
        result
    }
}

fn safe(name: &str) -> Result<&str> {
    ensure!(
        !name.is_empty()
            && Path::new(name)
                .components()
                .all(|c| matches!(c, Component::Normal(_))),
        "Expected a relative resource path"
    );
    Ok(name)
}

fn read(p: &Path) -> Result<String> {
    fs::read_to_string(p).with_context(|| p.display().to_string())
}

fn show_text(row: Node) {
    for field in ["DefaultText", "FemaleText", "GenderNeutralText"] {
        let text = value(row, field);
        if !text.is_empty() {
            println!("  {field} {text}");
        }
    }
}

fn ending(game: &Path, args: &[&str]) -> Result<()> {
    let [asset, number] = args else {
        bail!("Expected quest and ending ID")
    };
    let path = asset.replace('\\', "/");
    let relative = safe(
        path.strip_prefix("assets/data/quests/")
            .context("Unexpected quest path")?,
    )?;
    let xml = read(&game.join("data/quests").join(relative))?;
    let quest = parse(&xml)?;
    let state = quest
        .descendants()
        .find(|n| n.has_tag_name("QuestEndState") && value(*n, "EndStateID") == *number)
        .context("Unknown quest ending")?;
    println!("  Ending {number} {}", value(state, "DisplayName"));
    let table = Path::new(EZ)
        .join("quests")
        .join(relative)
        .with_extension("stringtable");
    let xml = read(&table)?;
    let doc = parse(&xml)?;
    let entries = index(&doc, "Entries", "Entry", "ID")?;
    let id = 30000i32
        .checked_add(number.parse()?)
        .context("Bad quest ID")?;
    println!("  Journal {} #{id}", table.display());
    show_text(*entries.get(&id).context("Missing journal entry")?);
    Ok(())
}

fn show_logic(n: Node, game: &Path) -> Result<()> {
    for section in n.children().filter(Node::is_element) {
        let name = section.tag_name().name();
        if name == "Conditionals"
            && section
                .descendants()
                .any(|c| c.has_tag_name("ExpressionComponent"))
        {
            // Preserve nested And/Or and negation instead of inferring eligibility.
            let raw = &section.document().input_text()[section.range()];
            println!("  {}", raw.split_whitespace().collect::<Vec<_>>().join(" "));
        }
        if !name.ends_with("Scripts") {
            continue;
        }
        for call in section.descendants().filter(|c| c.has_tag_name("Data")) {
            let function = value(call, "FullName");
            let args: Vec<_> = child(call, "Parameters")
                .into_iter()
                .flat_map(|p| p.children())
                .filter(Node::is_element)
                .map(|a| a.text().unwrap_or(""))
                .collect();
            println!("  {name} {function} {args:?}");
            if function.starts_with("Void TriggerQuestEndState(") {
                ending(game, &args)?;
            }
        }
    }
    Ok(())
}

fn display(game: &Path, table: &str, focus: Id, depth: usize) -> Result<()> {
    let stem = safe(table.trim_end_matches(".stringtable"))?;
    ensure!(
        stem.starts_with("conversations/"),
        "Use conversations/area/table"
    );
    let logic = read(&game.join("data").join(format!("{stem}.conversation")))?;
    let text = read(&Path::new(EZ).join(format!("{stem}.stringtable")))?;
    let (doc, translations) = (parse(&logic)?, parse(&text)?);
    let nodes = index(&doc, "Nodes", "FlowChartNode", "NodeID")?;
    let rows = index(&translations, "Entries", "Entry", "ID")?;
    ensure!(nodes.contains_key(&focus), "No logic node {focus}");
    let graph = Graph::new(&nodes)?;
    let actors: BTreeMap<_, _> = doc
        .descendants()
        .filter(|n| n.has_tag_name("CharacterMapping"))
        .map(|n| (value(n, "Guid"), value(n, "InstanceTag")))
        .filter(|(_, v)| !v.is_empty())
        .collect();
    println!("{stem} focus={focus} depth={depth}");
    for id in graph.window(focus, depth) {
        let Some(&n) = nodes.get(&id) else {
            println!("#{id} [missing logic target]");
            continue;
        };
        let kind = n
            .attribute(("http://www.w3.org/2001/XMLSchema-instance", "type"))
            .unwrap_or("unknown");
        let speaker = value(n, "SpeakerGuid");
        println!(
            "\n#{id} {kind} {} {}",
            actors.get(speaker).copied().unwrap_or(speaker),
            value(n, "BankNodePlayType")
        );
        for (label, map) in [("from", &graph.back), ("to", &graph.links)] {
            print!("  {label}");
            for (other, edge) in map.get(&id).into_iter().flatten() {
                print!(" {edge}#{other}");
            }
            println!();
        }
        for key in ["Comments", "ActorDirection"] {
            let note = value(n, key);
            if !note.is_empty() {
                println!("  {key} {note}");
            }
        }
        if let Some(&row) = rows.get(&id) {
            show_text(row);
        } else {
            println!("  [no string entry]");
        }
        show_logic(n, game).with_context(|| format!("node {id}"))?;
    }
    Ok(())
}

fn has_translation(row: Node) -> bool {
    ["DefaultText", "FemaleText", "GenderNeutralText"]
        .iter()
        .any(|key| {
            value(row, key)
                .split_once("[ZH]")
                .is_some_and(|(_, zh)| zh.chars().any(|c| !c.is_whitespace() && c != '\u{200b}'))
        })
}

fn audit(logic: &Path, table: &Path) -> Result<(Vec<Id>, Vec<Id>)> {
    let (raw, text) = (read(logic)?, read(table)?);
    let doc = parse(&raw)?;
    let ez = parse(&text)?;
    let nodes = index(&doc, "Nodes", "FlowChartNode", "NodeID")?;
    let rows = index(&ez, "Entries", "Entry", "ID")?;
    let graph = Graph::new(&nodes)?;
    let dangling = graph
        .back
        .keys()
        .filter(|id| !nodes.contains_key(id))
        .copied()
        .collect();
    let unmatched = rows
        .iter()
        .filter(|(id, row)| !nodes.contains_key(id) && has_translation(**row))
        .map(|(&id, _)| id)
        .collect();
    Ok((dangling, unmatched))
}

mod packs;

fn main() -> Result<()> {
    let args: Vec<_> = env::args().skip(1).collect();
    let game = PathBuf::from(
        env::var_os("POE_GAME_DATA_DIR")
            .context("Set POE_GAME_DATA_DIR to PillarsOfEternity_Data")?,
    );
    ensure!(
        game.join("data/conversations").is_dir(),
        "Invalid game data directory"
    );
    if args == ["--packs"] {
        return packs::build(&game);
    }
    if args == ["--coverage"] {
        let mut total = 0;
        let mut matched = 0;
        let mut flagged = 0;
        for file in include_str!("../../../docs/second_pass/claude_review_files.txt")
            .lines()
            .map(str::trim)
            .filter(|s| !s.is_empty())
            .collect::<BTreeSet<_>>()
        {
            total += 1;
            let p = game.join("data").join(file).with_extension("conversation");
            if p.is_file() && Path::new(EZ).join(file).is_file() {
                matched += 1;
                match audit(&p, &Path::new(EZ).join(file)) {
                    Ok((a, b)) if a.is_empty() && b.is_empty() => {}
                    Ok((dangling, unlinked)) => {
                        flagged += 1;
                        println!(
                            "Inspect {file} dangling_targets={dangling:?} unmatched_ZH={unlinked:?}"
                        );
                    }
                    Err(err) => {
                        flagged += 1;
                        println!("Inspect {file} {err:#}");
                    }
                }
            } else {
                println!("Unpaired {file}");
            }
        }
        println!("Exact path pairs {matched}/{total}, flagged pairs {flagged}");
        return Ok(());
    }
    ensure!(
        (2..=3).contains(&args.len()),
        "Usage: poe-context conversations/area/table ID [depth] | --coverage"
    );
    display(
        &game,
        &args[0],
        args[1].parse()?,
        args.get(2).map_or(Ok(1), |v| v.parse())?,
    )
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn graph_handles_choices_rejoins_cycles_and_bank_members() -> Result<()> {
        let doc = parse(
            r#"<ConversationData><Nodes>
        <FlowChartNode><NodeID>1</NodeID><Links>
        <FlowChartLink><ToNodeID>9</ToNodeID></FlowChartLink>
        <FlowChartLink><ToNodeID>5</ToNodeID><PointsToGhost>true</PointsToGhost></FlowChartLink>
        </Links></FlowChartNode>
        <FlowChartNode><NodeID>5</NodeID><Links><FlowChartLink><ToNodeID>9</ToNodeID></FlowChartLink></Links></FlowChartNode>
        <FlowChartNode><NodeID>9</NodeID><Links><FlowChartLink><ToNodeID>1</ToNodeID></FlowChartLink></Links>
        <ChildNodeIDs><int>13</int></ChildNodeIDs></FlowChartNode>
        <FlowChartNode><NodeID>13</NodeID></FlowChartNode>
        </Nodes></ConversationData>"#,
        )?;
        let g = Graph::new(&index(&doc, "Nodes", "FlowChartNode", "NodeID")?)?;
        assert_eq!(g.links[&1], [(9, "link"), (5, "ghost")]);
        assert_eq!(g.back[&9], [(1, "link"), (5, "link")]);
        assert_eq!(g.back[&13], [(9, "member")]);
        assert_eq!(g.window(13, 0), [13]);
        assert_eq!(g.window(13, 1), [13, 9]);
        assert_eq!(g.window(13, 20), [13, 9, 1, 5]);
        Ok(())
    }

    #[test]
    fn reject_ambiguous_entries_and_unsafe_paths() -> Result<()> {
        let xml =
            parse("<T><Entries><Entry><ID>2</ID></Entry><Entry><ID>2</ID></Entry></Entries></T>")?;
        assert!(index(&xml, "Entries", "Entry", "ID").is_err());
        assert!(safe("conversations/../outside").is_err());
        assert!(safe("/outside").is_err());
        Ok(())
    }

    #[test]
    fn ignore_blank_nodes_but_keep_female_alternatives() -> Result<()> {
        let xml = parse(
            "<T><Entry><DefaultText>[EN] X [ZH] &#8203;</DefaultText></Entry><Entry><FemaleText>[EN] X [ZH] 她</FemaleText></Entry></T>",
        )?;
        let flags: Vec<_> = xml
            .descendants()
            .filter(|n| n.has_tag_name("Entry"))
            .map(has_translation)
            .collect();
        assert_eq!(flags, [false, true]);
        Ok(())
    }
}
