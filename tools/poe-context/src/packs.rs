use super::*;
use std::fmt::Write;

fn lines(row: Node) -> String {
    let mut parts = Vec::new();
    for (key, label) in [
        ("DefaultText", ""),
        ("FemaleText", "女版 "),
        ("GenderNeutralText", "中性版 "),
    ] {
        let raw = value(row, key);
        let zh = raw.split_once("[ZH]").map_or(raw, |(_, z)| z).trim();
        if !zh.is_empty() {
            parts.push(format!(
                "{label}{}",
                zh.split_whitespace().collect::<Vec<_>>().join(" ")
            ));
        }
    }
    parts.join(" / ")
}

// Explicit stack keeps long conversations and cycles bounded.
fn order(nodes: &Index, graph: &Graph) -> Vec<(Id, usize)> {
    let mut seen = BTreeSet::new();
    let mut result = Vec::new();
    for root in nodes
        .keys()
        .filter(|n| !graph.back.contains_key(n))
        .chain(nodes.keys())
    {
        let mut stack = vec![(*root, 0)];
        while let Some((id, depth)) = stack.pop() {
            if !seen.insert(id) {
                continue;
            }
            result.push((id, depth));
            if let Some(edges) = graph.links.get(&id) {
                let next = depth + usize::from(edges.len() > 1);
                stack.extend(edges.iter().rev().map(|(to, _)| (*to, next)));
            }
        }
    }
    result
}

fn render(nodes: &Index, rows: &Index, graph: &Graph) -> Result<String> {
    let mut out = String::new();
    let mut speakers = BTreeMap::new();
    for (id, depth) in order(nodes, graph) {
        let Some(&n) = nodes.get(&id) else {
            writeln!(out, "#{id} 缺节点")?;
            continue;
        };
        let kind = n
            .attribute(("http://www.w3.org/2001/XMLSchema-instance", "type"))
            .unwrap_or("?");
        let role = match kind {
            "PlayerResponseNode" => "玩家".to_owned(),
            "TalkNode" => {
                let next = speakers.len() + 1;
                format!(
                    "对白{}",
                    speakers.entry(value(n, "SpeakerGuid")).or_insert(next)
                )
            }
            _ => kind.to_owned(),
        };
        let edges = graph
            .links
            .get(&id)
            .into_iter()
            .flatten()
            .map(|(to, k)| match *k {
                "link" => format!("#{to}"),
                _ => format!("{k}#{to}"),
            })
            .collect::<Vec<_>>()
            .join(" ");
        let conditional = child(n, "Conditionals")
            .is_some_and(|c| c.descendants().any(|x| x.has_tag_name("Data")));
        writeln!(
            out,
            "{}#{id} {role}{} {} → {edges}",
            "  ".repeat(depth.min(8)),
            if conditional { "[条件]" } else { "" },
            rows.get(&id).copied().map(lines).unwrap_or_default()
        )?;
        for d in n.descendants().filter(|c| c.has_tag_name("Data")) {
            let Some(p) = child(d, "Parameters") else {
                continue;
            };
            let args = p
                .children()
                .filter(Node::is_element)
                .filter_map(|c| c.text())
                .collect::<Vec<_>>();
            if args.iter().any(|a| a.ends_with(".quest")) {
                let section = d
                    .ancestors()
                    .find(|a| a.parent() == Some(n))
                    .context("script section")?;
                writeln!(
                    out,
                    "  · {} {} {} {}",
                    section.tag_name().name(),
                    value(d, "FullName"),
                    args.join(" "),
                    if value(d.parent().unwrap(), "Not") == "true" {
                        "[取反]"
                    } else {
                        ""
                    }
                )?;
            }
        }
    }
    Ok(out)
}

fn anchor(id: Id, node: Node, suffix: &str) -> Option<String> {
    let mut labels = Vec::new();
    for data in node.descendants().filter(|n| n.has_tag_name("Data")) {
        let Some(p) = child(data, "Parameters") else {
            continue;
        };
        let args = p
            .children()
            .filter(Node::is_element)
            .map(|a| a.text().unwrap_or(""))
            .collect::<Vec<_>>();
        if !args.first().is_some_and(|a| a.ends_with(suffix)) {
            continue;
        }
        let function = value(data, "FullName");
        let action = if function.contains(" TriggerQuestEndState(") {
            "写入"
        } else if function.contains(" IsQuestEndStateTriggered(") {
            "检查"
        } else {
            continue;
        };
        if let Some(journal) = args
            .get(1)
            .and_then(|s| s.parse::<u32>().ok())
            .and_then(|n| n.checked_add(30000))
        {
            labels.push(format!("{action}结局对应日志 {journal}"));
        }
    }
    if !labels.is_empty() {
        Some(format!("#{id}（{}）", labels.join("、")))
    } else if node
        .descendants()
        .any(|v| v.is_text() && v.text().is_some_and(|t| t.ends_with(suffix)))
    {
        Some(format!("#{id}"))
    } else {
        None
    }
}
pub(super) fn build(game: &Path) -> Result<()> {
    let dest = Path::new("tools/poe-context/target/packs");
    fs::create_dir_all(dest)?;
    let mut packs = BTreeMap::new();
    for item in fs::read_dir(Path::new(EZ).join("quests/companions"))? {
        let path = item?.path();
        if path.extension().and_then(|s| s.to_str()) != Some("stringtable") {
            continue;
        }
        let name = path
            .file_stem()
            .unwrap()
            .to_str()
            .context("quest name")?
            .to_owned();
        let raw = read(&path)?;
        let doc = parse(&raw)?;
        let rows = index(&doc, "Entries", "Entry", "ID")?;
        let mut summary = format!(
            "# {name}\n\n前情（任务起始日志） {}\n\n## 阶段、线索和可能结局\n",
            rows.get(&10000).copied().map(lines).unwrap_or_default()
        );
        for (id, row) in rows {
            if id != 10000 && has_translation(row) {
                writeln!(summary, "\n- {id} {}", lines(row))?;
            }
        }
        summary.push_str("\n## 关联对话及任务引用节点（非时间顺序）\n");
        packs.insert(name, summary);
    }
    let mut count = 0;
    let mut total = 0;
    for file in include_str!("../../../docs/second_pass/claude_review_files.txt")
        .lines()
        .map(str::trim)
        .filter(|s| !s.is_empty())
        .collect::<BTreeSet<_>>()
    {
        let path = game.join("data").join(file).with_extension("conversation");
        if !path.is_file() {
            continue;
        }
        let raw = read(&path)?;
        let refs: Vec<_> = packs
            .keys()
            .filter(|k| raw.contains(&format!("/{k}.quest")))
            .cloned()
            .collect();
        if refs.is_empty() {
            continue;
        }
        let doc = parse(&raw)?;
        let nodes = index(&doc, "Nodes", "FlowChartNode", "NodeID")?;
        let text = read(&Path::new(EZ).join(file))?;
        let translations = parse(&text)?;
        let rows = index(&translations, "Entries", "Entry", "ID")?;
        let graph = Graph::new(&nodes)?;
        let relative = Path::new(safe(file)?).with_extension("txt");
        let target = dest.join(&relative);
        fs::create_dir_all(target.parent().unwrap())?;
        fs::write(target, render(&nodes, &rows, &graph)?)?;
        for key in refs {
            let suffix = format!("/{key}.quest");
            let ids = nodes
                .iter()
                .filter_map(|(&id, &n)| anchor(id, n, &suffix))
                .collect::<Vec<_>>();
            writeln!(
                packs.get_mut(&key).unwrap(),
                "\n- [{}]({}) {}",
                relative.file_stem().unwrap().to_string_lossy(),
                relative.to_string_lossy().replace('\\', "/"),
                ids.join(" ")
            )?;
        }
        count += 1;
        total += nodes.len();
    }
    for (name, body) in &packs {
        fs::write(dest.join(format!("{name}.md")), body)?;
    }
    println!(
        "{} quests, {count} shared tables, {total} logic nodes in {}",
        packs.len(),
        dest.display()
    );
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn preserve_order_and_visit_shared_and_disconnected_nodes_once() -> Result<()> {
        let doc = parse(
            "<Root><Nodes><FlowChartNode><NodeID>0</NodeID></FlowChartNode><FlowChartNode><NodeID>1</NodeID></FlowChartNode><FlowChartNode><NodeID>2</NodeID></FlowChartNode><FlowChartNode><NodeID>3</NodeID></FlowChartNode></Nodes></Root>",
        )?;
        let nodes = index(&doc, "Nodes", "FlowChartNode", "NodeID")?;
        let mut graph = Graph::new(&nodes)?;
        graph.links.insert(0, vec![(2, "link"), (1, "link")]);
        graph.links.insert(2, vec![(1, "ghost")]);
        graph.links.insert(1, vec![(0, "link")]);
        assert_eq!(order(&nodes, &graph), [(0, 0), (2, 1), (1, 1), (3, 0)]);
        Ok(())
    }
    #[test]
    fn distinguish_ending_effect_from_condition() -> Result<()> {
        for (func, label) in [
            ("TriggerQuestEndState", "写入"),
            ("IsQuestEndStateTriggered", "检查"),
        ] {
            let xml = format!(
                "<Node><Data><FullName>Void {func}(String, Int32)</FullName><Parameters><string>a/test.quest</string><int>1</int></Parameters></Data></Node>"
            );
            let doc = parse(&xml)?;
            assert_eq!(
                anchor(12, doc.root_element(), "/test.quest"),
                Some(format!("#12（{label}结局对应日志 30001）"))
            );
            assert_eq!(anchor(12, doc.root_element(), "/other.quest"), None);
        }
        Ok(())
    }
}
