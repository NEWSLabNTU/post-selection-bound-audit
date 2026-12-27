"""Read only. Digests of the pages and programs named for this check, against what the lock, the note, the program list and the draft say.
Prints to stdout; writes nothing."""
import json
import re
from hashlib import sha256
from pathlib import Path

T5 = Path('D:/Codex/2026-10-23/task-5')
FR = T5 / 'cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final'
LOCK = T5 / 'cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md'
SIG = T5 / 'cl_mainline_signatures_20261224/SIGNATURE_RECORD_MTR_LOCK_AND_NDP_LOCK_20261224.md'
NOTE = T5 / 'cl_mainline_signatures_20261224/NOTE_TO_COORDINATOR_LOCKS_SIGNED_20261224.md'
MAY_OPEN = ['first_read_final', 'cl1335_mtr_womd_s7_registration\\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md',
            'cl1341_mtr_first_read_prep\\OWNER_FIRST_READ_ANSWERS_20261223.txt']
H = lambda p: sha256(Path(p).read_bytes()).hexdigest()
for p in (LOCK, SIG, NOTE):
    print(H(p), p.name)
print('lock digest in signature record:', H(LOCK) in SIG.read_text('utf-8'), '| in note:', H(LOCK) in NOTE.read_text('utf-8'))
print('--- pins of the lock')
for line in LOCK.read_text('utf-8').split('\n'):
    m = re.fullmatch(r'(C\d+) \| sha \| (T5\\[^|]+?) \| ([0-9a-f]{64})', line.strip())
    if m:
        ok = any(s in m[2] for s in MAY_OPEN)
        p = T5 / m[2][3:].replace('\\', '/')
        print(m[1], m[2].rsplit('\\', 1)[1], 'not opened (not named for me)' if not ok else ('same' if H(p) == m[3] else 'DIFFERENT ' + H(p)))
listed = (FR / 'PROGRAM_LIST_MTR_WOMD_FIRST_READ_20261224.json').read_text('utf-8')
draft = (FR / 'RELEASE_DRAFT_MTR_WOMD_20261224.json').read_text('utf-8')
print('--- three files of the column')
for n in ('staged_r11.py', 'check_records42.py', 'SHAPES42.txt', 'seed41.py', 'labels41.py', 'fit29/independent.py'):
    h = H(FR / 'code' / n)
    print(n, h[:12], 'in program list:', h in listed, '| in draft:', h in draft, '| in lock:', h in LOCK.read_text('utf-8'))
print('program list digest in draft:', H(FR / 'PROGRAM_LIST_MTR_WOMD_FIRST_READ_20261224.json') in draft)
print('draft keys:', list(json.loads(draft)))
print('--- words')
for p in (LOCK, SIG, NOTE):
    t = p.read_text('utf-8').split('\n')
    for w in ('S_donor', 'donor', '供体', 'minFDE', '坐标系', '父进程', '正控', '阳性对照', '文件夹', '挪', '自造', 'CausalAgents', '进出', '走到底', '标签行'):
        got = [i + 1 for i, x in enumerate(t) if w in x]
        if got:
            print(p.name[:16], w, got)
