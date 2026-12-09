"""Unit-test hand-authored calibration bookkeeping; no AI runs are executed."""
import json
from pathlib import Path
from score_revision import summarize

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = json.loads((ROOT / 'replication/calibration_expected.json').read_text())

for family in ('technical', 'education', 'narrative'):
    fixture = ROOT / 'benchmark' / 'calibration' / family / 'judgments.json'
    actual = summarize(json.loads(fixture.read_text()))
    assert actual == EXPECTED[family], f'{family} calibration differs from expected values'
    assert actual['A']['target_resolution_complete'] is True
    assert actual['A']['clean_revision'] is True
    assert actual['B']['target_resolution_complete'] is True
    assert actual['B']['clean_revision'] is False
    assert actual['C']['target_resolution_complete'] is False
    assert actual['C']['clean_revision'] is False
print('PASS: 3 independent synthetic fixtures, each with 3 declared revisions')
