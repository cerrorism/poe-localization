"""Regression checks for the turn-based localization update."""

import json
import re
import unittest
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import create_ez
from lib.paths import PROJECT_ROOT
from lib.stringtable import (
    get_en_entries_all_packages,
    read_stringtable,
    resolve_ez_file,
    write_stringtable,
)


def tokens(text):
    return Counter(re.findall(r"\{[^}]+\}|\[XB1_\w+\]|\[\w+ (?:Max|Min) Roll\]|\d+%", text))


class BuildTests(unittest.TestCase):
    def test_game_overrides(self):
        overrides = json.loads(Path(__file__).with_name("game_overrides.json").read_text(encoding="utf-8"))
        self.assertEqual(set(map(int, overrides["game/gui"])), {2463} | (set(range(2470, 2792)) - {2523}))
        for name, changes in overrides.items():
            source, _ = get_en_entries_all_packages(name, PROJECT_ROOT)
            current = read_stringtable(resolve_ez_file(name, PROJECT_ROOT))
            self.assertEqual(set(source), set(current))
            with TemporaryDirectory() as tmp:
                target = Path(tmp) / "test.stringtable"
                with patch.object(create_ez, "resolve_ez_file", return_value=target):
                    create_ez.create_ez_file(name)
                generated = read_stringtable(target)
            for key, text in changes.items():
                with self.subTest(name=name, key=key):
                    eid = int(key)
                    english = source[eid].default
                    self.assertEqual(bool(english), bool(text))
                    self.assertEqual(tokens(english), tokens(text))
                    self.assertEqual(current[eid].default, text)
                    self.assertEqual(generated[eid], current[eid])
                    self.assertIsNone(generated[eid].language)

    def test_language_round_trip(self):
        entries = read_stringtable(PROJECT_ROOT / "data/localized/en/text/game/gui.stringtable")
        self.assertEqual(entries[2470].language, "english")
        with TemporaryDirectory() as tmp:
            target = Path(tmp) / "gui.stringtable"
            write_stringtable(target, "game\\gui", entries)
            self.assertEqual(read_stringtable(target), entries)


if __name__ == "__main__":
    unittest.main()
