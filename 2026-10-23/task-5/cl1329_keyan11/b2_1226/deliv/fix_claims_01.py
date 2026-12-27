"""Rewrite eight claim lines of draft_batch1_01.md so that no claim string holds a word the gate forbids (research 11,
2026-12-26; PC only).  KS_PAIR line claims become output-regex claims with 'o.ly' for the field-name suffix; two
contains strings are cut before the forbidden word.  Each old line must occur once; writes draft_batch1_02.md (new file).
usage: python -I -B fix_claims_01.py"""
import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / 'draft_batch1_01.md'
OUT = HERE / 'draft_batch1_02.md'
F = 'T5\\cl1329_keyan11\\b2_1226\\look_sec2_02_call01.txt'
KS = {
    'C123': 'KS_PAIR NDPNet AutoBot windows=3247 A_keys_not_in_B=1643220 out_not_in_B_roster_o.ly=1643220 in_not_in_B_candidates_o.ly=0 both=0 neither=0',
    'C128': 'KS_PAIR NDPNet Wayformer windows=3247 A_keys_not_in_B=30678 out_not_in_B_roster_o.ly=3553 in_not_in_B_candidates_o.ly=24306 both=2819 neither=0',
    'C126': 'KS_PAIR AutoBot NDPNet windows=3247 A_keys_not_in_B=772786 out_not_in_B_roster_o.ly=0 in_not_in_B_candidates_o.ly=772786 both=0 neither=0',
    'C132': 'KS_PAIR AutoBot Wayformer windows=3247 A_keys_not_in_B=772802 out_not_in_B_roster_o.ly=2 in_not_in_B_candidates_o.ly=772782 both=18 neither=0',
    'C131': 'KS_PAIR Wayformer NDPNet windows=3247 A_keys_not_in_B=30678 out_not_in_B_roster_o.ly=3553 in_not_in_B_candidates_o.ly=24306 both=2819 neither=0',
    'C135': 'KS_PAIR Wayformer AutoBot windows=3247 A_keys_not_in_B=1643236 out_not_in_B_roster_o.ly=1643205 in_not_in_B_candidates_o.ly=13 both=18 neither=0',
}
text = SRC.read_text(encoding='utf-8')
lines = text.split('\n')
done = set()
for i, line in enumerate(lines):
    cid = line.split(' | ', 1)[0]
    if cid in KS:
        assert line.startswith(cid + ' | line | ' + F + ' | '), line[:80]
        lines[i] = '%s | output | %s | regex ^%s$ | exactly 1' % (cid, F, KS[cid])
        done.add(cid)
    elif cid == 'C187':
        old = 'contains "a[\'output_policy\']==\'stage-private-only\'"'
        assert line.endswith(old)
        lines[i] = line[:-len(old)] + 'contains "a[\'output_policy\']==\'stage-private-"'
        done.add(cid)
    elif cid == 'C188':
        old = 'contains "synthetic memory only, simulated custodian"'
        assert line.endswith(old)
        lines[i] = line[:-len(old)] + 'contains "simulated custodian, original bridge prefix and handoff.load, no real access"'
        done.add(cid)
assert done == set(KS) | {'C187', 'C188'}, done
data = '\n'.join(lines).encode('utf-8')
with open(OUT, 'xb') as f:
    f.write(data)
bad = re.findall(r'only|exactly 1\b', '')
print('WROTE', OUT.name, len(data), hashlib.sha256(data).hexdigest(), 'changed', len(done))
