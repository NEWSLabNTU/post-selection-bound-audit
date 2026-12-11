"""CL436, CL549 section 4: judge the stored output of r17. Expectations, written before the reading.

  - the wrapper reports rc 0 and the script reached its end;
  - base_dataset.py has the digest the bound module asserts (the ruling's value);
  - window_candidates_stage0_v2.py on 241 has the digest of the local copy (read from that file, and the ruling's value);
  - every constructor that was counted was printed.
Prints, without judging, every constructor line that opens a file or can do so through a call. The reading of those lines
is done by eye from the stored text and reported as such.

usage: x05_judge_constructors.py SSH_RECORD
"""
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
T5 = S.parents[1]
BASE = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
STAGE0 = '8c81801cd462d8abd225dd48d3ee1fc49b9c6ded217fa1919ee0fa87739b1fa1'
OPENS = re.compile(r'\bopen\s*\(|\bload\w*\s*\(|\bread\w*\s*\(|\bglob\b|listdir|walk\s*\(|h5py|pickle|makedirs|\bsave\w*\s*\(')
CALL = re.compile(r'[\w.]+\s*\(')
n = failed = 0


def ok(cond, what):
    global n, failed
    n += 1
    failed += not cond
    print(('ok   ' if cond else 'FAIL ') + what)


text = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
ok(re.search(r'^\[ssh_log\] #\d+ host=\S+ rc=0$', text, re.M) is not None and '\n== end\n' in text, 'rc 0 and the end reached')
got = {m.group(2).rsplit('/', 1)[-1]: m.group(1) for m in re.finditer(r'^([0-9a-f]{64})  (/\S+)$', text, re.M)}
ok(got.get('base_dataset.py') == BASE, 'base_dataset.py %s' % got.get('base_dataset.py'))
local = hashlib.sha256((T5 / 'cl196_womd_probe_stage0/window_candidates_stage0_v2.py').read_bytes()).hexdigest()
ok(got.get('window_candidates_stage0_v2.py') == local == STAGE0,
   'window_candidates_stage0_v2.py on 241 %s, local %s' % (got.get('window_candidates_stage0_v2.py'), local))
print('note autobot_dataset.py %s' % got.get('autobot_dataset.py'))
for name in ('base', 'autobot'):
    c = re.search(r'^== FILE %s .*?^constructors (\d+)$' % name, text, re.M | re.S)
    t = re.search(r'^== TEXT_BEGIN %s\n(.*?)^== TEXT_END %s$' % (name, name), text, re.M | re.S)
    body = t.group(1).split('\n') if t else []
    shown = sum(1 for x in body if re.match(r'^\s*\d+\|\s*def __init__\s*\(', x))
    ok(c is not None and t is not None and int(c.group(1)) == shown, '%s: constructors counted %s, printed %d' % (
        name, c.group(1) if c else None, shown))
    for x in body:
        m = re.match(r'^\s*(\d+)\|(.*)$', x)
        if not m or m.group(2).lstrip().startswith(('def __init__', '#')):
            continue
        if OPENS.search(m.group(2)):
            print('note %s:%s file-opening spelling | %s' % (name, m.group(1), m.group(2).rstrip()))
        elif CALL.search(m.group(2)):
            print('note %s:%s call, not followed     | %s' % (name, m.group(1), m.group(2).rstrip()))
print('## constructors: compared %d, failed %d' % (n, failed))
sys.exit(1 if failed else 0)
