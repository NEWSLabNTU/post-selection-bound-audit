# -*- coding: utf-8 -*-
"""Rebuild the two files Fable wrote in the API sandbox (r2 call) from the saved raw response. Reads only
cl638_feasibility_survey_fable/RESPONSE_CL638_FABLE_r2_cont1_RAW.json. Replays, in order: block 40 (file create),
block 48 (9 exact replacements), block 51 (two tables turned into lists), block 54 (search log built from literals).
The two python bodies of blocks 48/51/54 are taken from the response itself; block 54 is cut before its shell lines.
Checks the results against the sizes the sandbox printed (24536 and 21086 bytes). Exclusive create. _02: the word list matched "too_many_requests" inside the log data; it now looks for "import requests"."""
import json, pathlib, re, sys, os, hashlib, subprocess, tempfile
T5 = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(__file__).resolve().parent
c = json.load(open(T5 / 'cl638_feasibility_survey_fable' / 'RESPONSE_CL638_FABLE_r2_cont1_RAW.json', encoding='utf-8'))['content']
assert c[40]['input']['command'] == 'create' and c[40]['input']['path'] == '/tmp/REPORT_CL638.md'
work = pathlib.Path(tempfile.mkdtemp())
(work / 'REPORT_CL638.md').write_text(c[40]['input']['file_text'], encoding='utf-8', newline='')
def body(i):
    m = re.search(r"python3 - <<'E'\n(.*?)\nE\n", c[i]['input']['command'] + '\n', re.S)
    return m.group(1)
(work / 'cl638_log2.jsonl').write_text('')   # _03: the sandbox-side log of the second request (2305 bytes) was never returned; its entries are missing
for i in (48, 51, 54):
    b = body(i)
    bad = [w for w in ('import os', 'subprocess', 'socket', 'urllib', 'import requests', 'shutil', 'eval(', 'exec(', '__') if w in b]
    assert not bad, (i, bad)
    r = subprocess.run([sys.executable, '-I', '-c', b], cwd=str(work), capture_output=True, text=True)
    print('block', i, 'rc', r.returncode, r.stdout.strip().split('\n')[0][:120], r.stderr[-200:])
    assert r.returncode == 0
for name, size in (('REPORT_CL638.md', 24536), ('SEARCH_LOG_CL638.json', 21086)):
    b = (work / name).read_bytes()
    print(name, len(b), 'expected', size, hashlib.sha256(b).hexdigest())
    if name.startswith('REPORT'):
        assert len(b) == size
    dst = OUT / name.replace('CL638', 'CL638_FABLE_r2_RECOVERED' if name.startswith('REPORT') else 'CL638_FABLE_r2_PARTIAL')
    with open(dst, 'xb') as g:
        g.write(b)
