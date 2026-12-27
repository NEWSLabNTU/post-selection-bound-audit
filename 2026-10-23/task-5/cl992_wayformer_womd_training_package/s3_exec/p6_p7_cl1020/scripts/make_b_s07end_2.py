"""Draft of the return on seed 07's finished chain; the table is read from the stored final reading."""
import re
from pathlib import Path
D = Path(__file__).resolve().parents[1]
t = (D / 'records/READ_FINAL_S07_241.txt').read_text(encoding='utf-8')
rows = re.findall(r'^SEG (\d+) s07_(\S+) SEAL_OK (\S{64}) .*?rows (\S+) amplitude (\S+) .*?wall (\S+) ', t, re.M)
assert len(rows) == 11 and t.count('SAME_AS_06 True') == 11 and 'RC 0' in t
out, claims = [], []
for n, name, seal, r, a, wall in rows:
    c = 'C%d' % (20 + int(n))
    out.append('| %s | %s | %s… | %s | %s | %s [%s] |' % (n, name.replace('_', ' '), seal[:8], '-' if a == 'None' else a, '-' if r == 'None' else '{:,}'.format(int(r)), '{:,.0f} s'.format(float(wall)), c))
    claims.append('%s | line | @R\\READ_FINAL_S07_241.txt | @LINE:SEG %s s07 | contains "SEAL_OK %s"' % (c, n, seal))
R = '@R\\READ_FINAL_S07_241.txt'
text = r'''# Seed 07's later chain is complete: all 11 segments sealed, no failure, no re-arm [C01]

Tier 1 - if this is wrong a later step reads an incomplete set; recovered by: every reader checks the seal digest first, and the sets can be made again.
Action: none

Written {{NOW}}, session 「Wayformer WOMD 缓存构建执行」, for 科研（8）, under release CL1095 r2 [C02] and release CL1063 [C03], skills release `T5\cl635_skills_release_active`, reviewer tools v6.

**Result.** Seed 07's zero gates and ten positive sets ended on 12-14 at 06:31:43, every segment with return code 0 and a seal [C01]. The re-arm program ended "chain complete" with 0 re-arms [C04]. With this, the P7 sets of seeds 06 and 07 are both complete [C05][N01]. No evaluation truth was read [N01].

Nothing in this report needs a ruling. The request in my CL1162 delivery is still open: the four generator files and write access to `/home` for seed 08 [C06].

## 1 The eleven segments

| No. | Set | Seal | Amplitude, m | Rows | Wall time |
|---|---|---|---|---|---|
TABLE

- **Seals:** for each set I read the seal's top files again and compared their digests, counted the files against the sealed list, and checked mode 444; all 11 agree [C07][N01]. I did not hash every one of the 84 GB of shards again; the programs read each shard back when they wrote it [C08].
- **Same as seed 06:** windows, rows, code digest, action cache and input window set are equal in all 11 pairs [C05].
- All ten positive sets were given the seal of these zero gates [C09].

## 2 Zero gates of seed 07

| | |
|---|---|
| R, first 30 steps | largest difference 1.14e-5 m, limit 1e-3 m [C10][C11] |
| R, all 60 steps, reported only | 4.08e-5 m [C10] |
| Probability | 7.15e-7 [C10] |
| Top-1 changes; windows investigated | 0; 0 [C10] |
| Rows | R 2,996,460 over 3,247 windows; V 3,150,786 over 5,858 windows [C10][C12] |

## 3 Raw events asked for by CL1095

- `failed`, `moved_aside`, `started_again`, `moved_back`: none [C13]; the program's record holds only armed, program, launched, release_read and end [C13].
- No FAILED file and no folder moved aside, so no failed output to measure [C14].
- `/mnt/evo`: 123.32 GB free at 11:01 [C15]. My CL1162 forecast was 125.24 GB if nobody else wrote [C16]; the 1.9 GB between them are not mine and I did not look for them [N01].

## 4 The reading gap

The PC could not reach 241 from 03:47 until 11:00 [C17][C18]. I reconnected WiFi and both VPNs once at 04:13, without effect; the cause is not known [C19][N01]. The chain ran in 241's tmux and was not affected [C01].

## 5 Raw text

`records\READ_FINAL_S07_241.txt` [C07], script digest recorded before the run [C31].

```claims
C01 | line | F | @LINE:CHAIN 11 | contains "11 segments, ended 11 rc [0] sealed [True] {'status': 'completed', 'time': '2026-12-14T06:31:43+08:00'}"
C02 | sha | T5\cl1095_release_cl1064_chain_rearm_wfwomd\RELEASE_CL1095_WFWOMD_CHAIN_REARM_r2.md | @SHA
C03 | sha | T5\cl1063_gate_cl1058_f1_z_wfwomd\RELEASE_CL1063_WFWOMD_LET_GO_AND_LATER.md | @SHA
C04 | line | F | @LINE:REARM | contains "'rearms': 0, 'result': 'chain complete', 'status': 'completed'"
C05 | line | F | @LINE1:SAME_AS_06 True | contains "SAME_AS_06 True"
C06 | sha | @P\DELIVERY_CL1162_EVO_SPACE_AND_S08_TO_HOME_20261214.md | @SHA
C07 | sha | F | @SHA
C08 | line | @P\code\p7g\noise_wf.py | @LINE:has read the shard back | contains "produce() has read the shard back from disk"
C09 | line | F | @LINE:ZERO_SEAL_USED | contains "ZERO_SEAL_USED_BY_ALL True"
C10 | line | F | @LINE:ZERO { | contains ""max_abs_probability": 7.152557373046875e-07, "max_abs_xy60_m": 4.076957702636719e-05, "max_abs_xy_m": 1.1444091796875e-05, "rows": 2996460"
C11 | line | @P\code\p7g\noise_r30.py | @LINE:R_LIMIT | contains "(1e-3, 1e-4)"
C12 | line | F | @LINE:ZERO { | contains ""V": {"rows": 3150786, "windows": 5858}"
C13 | line | F | @LINE:REARM | contains "kinds ['armed', 'end', 'launched', 'program', 'release_read']"
C14 | line | F | @LINE:FAILED_FILES | contains "FAILED_FILES [] MOVED []"
C15 | line | F | @LINE:FREE | contains "123324112896"
C16 | line | @R\EVO_SPACE_NUMBERS_CL1162.txt | @LINE:free now | contains "125.24 GB"
C17 | line | @R\WATCH_LATER_S07_console.txt | @LINE:=== 2026-12-14T03:47 | contains "2026-12-14T03:47"
C18 | line | @R\WATCH_LATER_S07_console.txt | @LINE:=== 2026-12-14T11:00 | contains "2026-12-14T11:00"
C19 | line | T5\net_tools\records\reconnect_20261214_041335.txt | @LINE:port22 10.4.42.241 | contains "NO"
CLAIMS
C31 | sha | @R\PRE_RUN_SHA_FINAL_S07.txt | @SHA
N01 | nocode | my statement on what I did or did not look at, or the two results above taken together
```
'''
text = text.replace('TABLE', '\n'.join(out)).replace('CLAIMS', '\n'.join(claims)).replace(' | F | ', ' | %s | ' % R)
(D / 'drafts/BS07END_draft2.md').write_bytes(text.encode())
