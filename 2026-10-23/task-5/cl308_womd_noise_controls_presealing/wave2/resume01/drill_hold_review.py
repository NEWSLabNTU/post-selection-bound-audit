"""Local drill of s87_hold_review.remote.sh on fixture directories.  Nothing is sent to 241.

EXPECTATIONS, written before the first run (case: exit code, files created, other files changed):
  dir_present      0, exactly work/status/STOP_review_20261008, none;  output shows ls -l and the file's digest
  dir_absent       3, none, none;                                      the directory is not created
  file_exists      4, none, none;                                      the existing file keeps its bytes
  seal_started     5, none, none;                                      ruling 1, last paragraph
  other_seed_seal  0, exactly the one file, none;                      wave-1 seal lines must not refuse the hold
  log_absent       6, none, none
  empty_file       4, none, none;                                      an empty existing file is not written into
The three cases the ruling names are the first three.  After dir_present, line 9 of the deployed stage.sh (local copy
with the manifest's digest) is run on that fixture: it must exit 7; on a fixture without the file it must go on.
The only substitution is the literal root, by exact count; nvidia-smi is a shell function.
"""
import datetime
import hashlib
import pathlib
import re
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
W = HERE.parent
REAL = '/home/thsxw/cl131/cl308_womd_noise_w1'
FILE = 'work/status/STOP_review_20261008'
bash = shutil.which('bash')
if not bash or 'system32' in bash.lower() or 'windowsapps' in bash.lower():
    sys.exit('no Git bash: %r' % bash)


def sha(b):
    return hashlib.sha256(b).hexdigest()


raw = (HERE / 's87_hold_review.remote.sh').read_bytes()
src = raw.decode('utf-8')
root = W / 'records' / ('hold_review_drill_' + datetime.datetime.now().strftime('%Y%m%d_%H%M%S'))
root.mkdir()
results = []


def check(name, got, want):
    results.append(got == want)
    print('%s %s%s' % ('PASS' if got == want else 'DIFFERENT', name, '' if got == want else ' got %r want %r' % (got, want)))


print('script sha256', sha(raw))
check('LF only, ASCII', [b'\r' in raw, all(c < 128 for c in raw)], [False, True])
check('first line is nvidia-smi', src.startswith('nvidia-smi '), True)
check('literal root occurrences', src.count(REAL), 5)
check('no variable inside a path', re.findall(r'/home/\S*\$', src), [])
code = '\n'.join(x for x in src.split('\n') if not x.startswith('#'))
check('redirections in code: the one literal target', re.findall(r'>\s*([^\s;]+)', code), [REAL + '/' + FILE])
check('no signal, delete, move or copy command',
      re.findall(r'(?<![\w-])(kill|pkill|killall|rm|rmdir|mv|cp|tee|touch|mkdir|truncate)\b', code), [])
check('no YIELD in code', 'YIELD' in code, False)
wrapper = (W.parent.parent / 'cl131_post_seed2_tools' / 'phase_b' / 'ssh_log.py').read_text(encoding='utf-8')
deny = re.search(r'^DENY = re\.compile\(r"(.+)"\)$', wrapper, re.M).group(1)
check('wrapper deny pattern does not match', re.findall(deny, src), [])

WAVE1 = '2026-11-21T15:39:49,0+08:00 seal_20261006 start mode=cpu\n2026-11-22T23:27:29,7+08:00 pos_20261008_N1_0 start mode=gpu:x\n'
CASES = [
    ('dir_present', {'work/status/stages.log': '2026-11-22T23:27:29,7+08:00 pos_20261008_N1_0 start mode=gpu:x\n'}, 0, [FILE]),
    ('dir_absent', {'work/other': 'x\n'}, 3, []),
    ('file_exists', {'work/status/stages.log': 'x\n', FILE: 'earlier\n'}, 4, []),
    ('seal_started', {'work/status/stages.log': '2026-11-23T13:00:00,0+08:00 seal_20261008 start mode=cpu\n'}, 5, []),
    ('other_seed_seal', {'work/status/stages.log': WAVE1}, 0, [FILE]),
    ('log_absent', {'work/status/H5GUARD.jsonl': '{}\n'}, 6, []),
    ('empty_file', {'work/status/stages.log': 'x\n', FILE: ''}, 4, []),
]


def snap(d):
    return {p.relative_to(d).as_posix(): sha(p.read_bytes()) if p.is_file() else 'dir' for p in d.rglob('*')}


for name, files, rc, created in CASES:
    d = root / name
    d.mkdir()
    for rel, content in files.items():
        p = d / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, 'xb') as f:
            f.write(content.encode())
    before = snap(d)
    body = src.replace(REAL, "'%s'" % d.as_posix())
    body = 'nvidia-smi() { echo "0, 9000 MiB"; }\n' + body
    p = subprocess.run([bash, '--noprofile', '--norc', '-s'], input=body.encode(), stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, timeout=120)
    out = p.stdout.decode('utf-8', 'replace').replace('\r', '')
    after = snap(d)
    print('-- %s output' % name)
    print(out.rstrip())
    check(name + ': exit', p.returncode, rc)
    check(name + ': created', sorted(set(after) - set(before)), created)
    check(name + ': others unchanged', {k: after.get(k) for k in before}, before)
    if created:
        check(name + ': ls -l and digest printed',
              [bool(re.search(r'^-[rwx-]{9}.*STOP_review_20261008$', out, re.M)), after[FILE] in out, '=== end' in out],
              [True, True, True])
    else:
        check(name + ': says NOT WRITTEN', 'NOT WRITTEN' in out, True)

stage = (W.parent / 'wave1' / 'code' / 'stage.sh').read_bytes()
manifest = dict((n, h) for h, n in (x.split(None, 1) for x in
                (W / 'records' / 'manifest_w2.sha256').read_text(encoding='utf-8').splitlines() if x.strip()))
check('stage.sh copy = manifest', sha(stage), manifest['stage.sh'])
line9 = stage.decode().split('\n')[8]
print('stage.sh line 9:', line9)
control = root / 'control' / 'work' / 'status'
control.mkdir(parents=True)
for name, d, want in (('with the hold file', root / 'dir_present' / 'work' / 'status', 7), ('without it', control, 0)):
    body = "S='%s'; NAME=seal_20261008\n%s\nexit 0\n" % (d.as_posix(), line9)
    p = subprocess.run([bash, '--noprofile', '--norc', '-s'], input=body.encode(), timeout=120)
    check('stage entry ' + name, p.returncode, want)
print('checks %d, different %d; fixtures %s' % (len(results), results.count(False), root.name))
print('not covered: 241 itself; a stage starting between the seal test and the write; a write that fails part-way')
sys.exit(0 if all(results) else 1)
