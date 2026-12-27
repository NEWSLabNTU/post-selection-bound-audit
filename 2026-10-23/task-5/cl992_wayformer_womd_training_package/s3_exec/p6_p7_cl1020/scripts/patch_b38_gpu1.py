"""The other user's jobs on 241 GPU1 change; section 6 and the top line say so now (records/GPU1_OTHERS_02_241.txt)."""
from pathlib import Path
f = Path(__file__).resolve().parents[1] / 'drafts/B38_draft.md'
t = f.read_text(encoding='utf-8')
for old, new in [
    ("another user's job has been on 241 GPU1 since 21:24 [C56].", "another user keeps starting jobs on 241 GPU1 this evening [C56][C69]."),
    ("- **Another user's job on GPU1** (PID 1664113, started 21:24:31 [C56]). Its memory goes up and down: 6,428 MiB at 21:42:55 [C57], 9,668 MiB at 21:38:48 [C58].",
     "- **Another user's jobs on GPU1.** They come one after the other, and their memory goes up and down. One (PID 1664113, started 21:24:31 [C56]) held 9,668 MiB at 21:38:48 [C58] and 6,428 MiB at 21:42:55 [C57]. At 22:57:48 that one was gone and two others, started 22:23:08 [C69] and 22:29:33 [C70], held 3,426 MiB [C71] and 5,092 MiB [C72]."),
    ('With 9,668 MiB beside it that makes', 'With 9,668 MiB beside it, the highest I have seen, that makes'),
    ('when the other job is low', 'when the other job is low') if False else ('find 22,928 MiB free while the other job is low, start, and run out of memory when that job grows.', 'find 22,928 MiB free while the other user\'s jobs are low or between two of them, start, and run out of memory when the next one grows.'),
    ('or tells us how high the job goes;', 'or tells us how high the jobs go together;'),
    ('N01 | nocode |',
     'C69 | line | @REC\\GPU1_OTHERS_02_241.txt | @LINE:1795561 waynech | contains "Sat Dec 12 22:23:08 2026"\n'
     'C70 | line | @REC\\GPU1_OTHERS_02_241.txt | @LINE:2776186 waynech | contains "Sat Dec 12 22:29:33 2026"\n'
     'C71 | line | @REC\\GPU1_OTHERS_02_241.txt | @LINE:d439a581, 1795561 | contains "3426 MiB"\n'
     'C72 | line | @REC\\GPU1_OTHERS_02_241.txt | @LINE:d439a581, 2776186 | contains "5092 MiB"\n'
     'N01 | nocode |'),
]:
    assert t.count(old) == 1, (t.count(old), old)
    t = t.replace(old, new)
f.write_bytes(t.encode('utf-8'))
