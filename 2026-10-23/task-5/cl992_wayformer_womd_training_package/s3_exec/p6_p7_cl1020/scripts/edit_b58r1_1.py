"""B58R1 after gate test 1 (12 annotation flags): digests without a bound file go out of the text, the events are cited by file and lines, two sentences get their tags."""
import sys
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'drafts/B58R1_draft.md'
t = p.read_text(encoding='utf-8')
def rep(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
rep('| Checkpoint digest | 5930d1359f27b6541625049c5e9976e8d7920f320ba7e6016522f439f8fee1bb [C05] |', '| Checkpoint digest | begins with 5930d135; the same on 142, on landing and in the preflight, in full in the cited lines [C04][C05][C16] |')
rep('One connection carried all three scripts (ssh_log #7299); the return codes', 'One connection carried all three scripts, ssh_log #7299 [C26]; the return codes')
i = t.index('The events as they stood at'); j = t.index('I look again before segment 1 ends')
t = t[:i] + """The content of the event files as it stood at 14:04:00 (ssh_log #7302) is in `records\\WATCH_S07_READ1.txt`, lines @EVL, in full but for state lines before the last one [C30]. In short:

| Step | Events by 14:04:00 |
|---|---|
| 1 pause | armed 14:02:28; release file moved aside 14:02:28, during segment 7, last ended 6 [C07] |
| 2 start | armed 14:02:33; waits for step 1 [C64] |
| 3 resume | armed 14:02:38; waits for step 2 [C65] |
| seed 07's later step | armed 14:03:14; waits for seed 06's chain and for step 2 [C66] |

""" + t[j:]
rep('Its events are the last block in section 3.', 'Its events are the last row of the table in section 3.')
rep('**Leftover steps of rehearsal CL1058_01:** none.', '**Leftover steps of rehearsal CL1058_01:** none [N03].')
rep('N01 | nocode', """C64 | line | @R\\WATCH_S07_READ1.txt | @LINE:"step": "start" | contains "14:02:33"
C65 | line | @R\\WATCH_S07_READ1.txt | @LINE:"step": "resume" | contains "14:02:38"
C66 | line | @R\\WATCH_S07_READ1.txt | @LINE:"step": "later" | contains "14:03:14"
N01 | nocode""")
p.write_bytes(t.encode())
