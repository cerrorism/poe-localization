#!/usr/bin/env python3
"""Report per-area review progress against the master file list."""

import sys
from pathlib import Path

AREAS = [
    ("00_dyrwood", 54),
    ("07_gilded_vale", 111),
    ("01_defiance_bay_copperlane", 117),
    ("02_defiance_bay_first_fires", 59),
    ("03_defiance_bay_ondra_gift", 92),
    ("04_defiance_bay_brackenbury", 95),
    ("05_defiance_bay_heritage_hill", 14),
    ("06_stronghold", 47),
    ("08_wilderness", 45),
    ("10_od_nua", 30),
    ("11_hearthsong", 55),
    ("12_oldsong", 54),
    ("13_twin_elms_elms_reach", 38),
    ("14_burial_isle", 21),
    ("15_yenwood", 7),
    ("px1_00_stalwart_village", 70),
    ("px1_01_ogre_camp", 8),
    ("px1_02_durgans_battery", 46),
    ("px1_03_wilderness", 19),
    ("px1_04_mercenary_camp", 24),
    ("px2_00_stalwart_village", 41),
    ("px2_02_durgans_battery", 17),
    ("px2_03_abbey", 25),
    ("px2_04_eyeless_stronghold", 9),
    ("px2_05_wildernesses", 50),
    ("px2_06_stronghold", 1),
    ("px2_08_yenwood", 6),
]

root = Path(__file__).parent.parent
done_file = root / "docs/second_pass/claude_review_done.txt"
total_file = root / "docs/second_pass/claude_review_files.txt"

done_lines = done_file.read_text(encoding="utf-8").splitlines()
total_lines = total_file.read_text(encoding="utf-8").splitlines()

total_done = sum(1 for l in done_lines if l.strip())
total_files = sum(1 for l in total_lines if l.strip())

print(f"{'Area':<42} {'Done':>4}  {'Total':>5}  {'%':>4}  Status")
print("-" * 70)

grand_done = 0
grand_est = 0
for area, est in AREAS:
    done = sum(1 for l in done_lines if area in l)
    grand_done += done
    grand_est += est
    pct = int(done / est * 100) if est else 0
    if done >= est:
        status = "DONE"
    elif done > 0:
        status = "partial"
    else:
        status = ""
    print(f"{area:<42} {done:>4}  {est:>5}  {pct:>3}%  {status}")

print("-" * 70)
overall_pct = int(grand_done / grand_est * 100) if grand_est else 0
print(f"{'TOTAL':<42} {grand_done:>4}  {grand_est:>5}  {overall_pct:>3}%")
print()
print(f"done.txt entries: {total_done}  |  master list: {total_files}")
