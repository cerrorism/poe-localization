#[test]
#[ignore = "requires local game data in POE_GAME_DATA_DIR"]
fn kana_branch_endings() {
    for (focus, node, state, journal) in [
        (
            "102",
            "#111 TalkNode",
            "Ending 0 Kana is Encouraged",
            "#30000",
        ),
        (
            "103",
            "#109 TalkNode",
            "Ending 1 Kana is Discouraged",
            "#30001",
        ),
    ] {
        let output = std::process::Command::new(env!("CARGO_BIN_EXE_poe-context"))
            .current_dir(concat!(env!("CARGO_MANIFEST_DIR"), "/../.."))
            .args([
                "conversations/companions/companion_cv_kana_od_nua",
                focus,
                "2",
            ])
            .output()
            .unwrap();
        assert!(
            output.status.success(),
            "{}",
            String::from_utf8_lossy(&output.stderr)
        );
        let text = String::from_utf8(output.stdout).unwrap();
        let branch = text
            .split_once(node)
            .unwrap()
            .1
            .split("\n#")
            .next()
            .unwrap();
        assert!(
            branch.contains(state) && branch.contains(journal),
            "{branch}"
        );
    }
}
