"""Read only named administrative premises. No imports of application code."""
from pathlib import Path
from hashlib import sha256
import re

here = Path(__file__).resolve().parent
t5 = next(parent for parent in here.parents if parent.name == 'task-5')
dispatch = t5 / 'cl_mainline_coord_resume_20261226/takeover/ORIGINAL_DUTIES_30K.md'
def verify(label, observed, expected):
    print(label, 'observed', observed, 'expected', expected, flush=True)
    if observed != expected:
        raise ValueError(label)

def read(path, expected):
    data = path.read_bytes()
    verify(path.name, sha256(data).hexdigest(), expected)
    return data.decode('utf-8-sig').splitlines()

def receipt(path, digest, target):
    lines = read(path, digest)
    verify(path.name+' fill', lines[1], 'draft sha256 after fill: '+target)
    verify(path.name+' end', lines[-1], 'RESULT: PASS')

pin = 'ef6111a3e01847933ee6aee3a82b8ec74bf9f72c80c5eaf1ba5ceb73de3b9d68'
receipt(dispatch.with_name('CLAIMS_ORIGINAL_DUTIES_30K.txt'),
        'e60a6faf920f8f12d3c8c3e1e236dc3347da83da9ba238fc8edd807cde71e48a', pin)
lines = read(dispatch, pin)
refs = {}
for line in lines:
    if ' | sha | T5\\' in line:
        key, kind, path, digest = line.split(' | ')
        refs[int(key[1:])] = (t5 / path[3:], digest)
for key, other in [(8928,8929),(8741,8742),(8855,8856),(8903,8904),(8914,8915)]:
    receipt(*refs[other], refs[key][1])
for key in [7012,7013,7014,7015,8922,8928,8741,8912,8867,8855,8903,8914]:
    read(*refs[key])
read(here.parents[1] / 'MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md',
     '291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d')
for line in (here / 'calls.txt').read_text(encoding='utf-8').splitlines():
    print('record', line)
    hits = re.findall(r'(?i)\b(?:Remove-Item|Move-Item|Clear-Content|rm|del|ssh|scp|sudo|kill|push|reset)\b',line)
    verify('destructive/remote tokens', hits, [])
print('Administrative identity checks only. No machine issue or site assertion.')
