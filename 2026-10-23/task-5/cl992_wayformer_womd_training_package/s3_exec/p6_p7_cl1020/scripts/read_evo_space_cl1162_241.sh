# read-only (CL1162 section 3): size of every set of seeds 06 and 07, free space of /mnt/evo, size of what our account owns at the top of /mnt/evo.
# Folders of other users are named with their owner and not entered.  Protected names and womd_eval/raw are not entered, and protected names are not printed.
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
date '+NOW %F %T %z'
df -B1 /mnt/evo /home/thsxw/wf_p7_cl1020
nice -n 19 ionice -c3 timeout 500 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
import json, os, pwd, re, time
from pathlib import Path
W = '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020'
SKIP = re.compile(r'truth|sealed|confirmation|judgement|真值|封存|_s$|^cl\d+s(_|$)', re.I)
FORBID = {'/mnt/evo/thsxw/womd_eval/raw'}
SINCE = 1797162415                      # 2026-12-13 19:46:55 +0800, the last reading before this one that has a size of the seed 07 chain
me, dev = os.getuid(), os.stat('/mnt/evo').st_dev
name = lambda uid: pwd.getpwuid(uid).pw_name if uid in {p.pw_uid for p in pwd.getpwall()} else str(uid)
links = set()


def walk(top):
    """allocated bytes, apparent bytes, files, allocated bytes of files changed since SINCE, folders not entered by reason"""
    got = dict(alloc=0, size=0, files=0, new=0, protected=0, others=0, unreadable=0, forbidden=0)
    stack = [top]
    while stack:
        folder = stack.pop()
        try:
            rows = list(os.scandir(folder))
        except OSError:
            got['unreadable'] += 1
            continue
        for e in rows:
            try:
                st = e.stat(follow_symlinks=False)
            except OSError:
                got['unreadable'] += 1
                continue
            if e.is_dir(follow_symlinks=False):
                if SKIP.search(e.name): got['protected'] += 1
                elif e.path in FORBID: got['forbidden'] += 1
                elif st.st_uid != me: got['others'] += 1
                elif st.st_dev == dev: stack.append(e.path)
                got['alloc'] += st.st_blocks * 512
                continue
            if st.st_nlink > 1:
                if st.st_ino in links: continue
                links.add(st.st_ino)
            got['files'] += 1
            got['alloc'] += st.st_blocks * 512
            got['size'] += st.st_size
            if max(st.st_mtime, st.st_ctime) > SINCE: got['new'] += st.st_blocks * 512
    return got


def free():
    s = os.statvfs('/mnt/evo')
    return s.f_bavail * s.f_frsize


print('FREE', free(), time.strftime('%F %T'))
sets = sorted(e.name for e in os.scandir(W + '/sets') if e.is_dir() and not SKIP.search(e.name))
for n in sets:
    p = W + '/sets/' + n
    print('SET', n, 'SEAL' if os.path.exists(p + '/SEAL.json') else 'OPEN', json.dumps(walk(p), sort_keys=True), flush=True)
doc = json.loads(Path(W + '/RELEASE/RELEASE_P7_S07_LATER.json').read_bytes())
print('CHAIN07', ' '.join(s['output'].rsplit('/', 1)[1] for s in doc['segments']))
for d in ('waiter_s07_later', 's07_rearm_chain'):
    for line in Path(W, d, 'events.jsonl').read_text().splitlines():
        if '"kind": "state"' not in line: print('EVENT', d, line[:420])
    print('EXIT', d, os.path.exists('%s/%s/EXIT.json' % (W, d)))
print('FREE', free(), time.strftime('%F %T'), flush=True)
links.clear()
for e in sorted(os.scandir('/mnt/evo'), key=lambda e: e.name):
    if SKIP.search(e.name):
        print('TOP a protected name, not entered'); continue
    st = e.stat(follow_symlinks=False)
    if not e.is_dir(follow_symlinks=False): print('TOP', e.name, 'owner', name(st.st_uid), 'no folder, allocated', st.st_blocks * 512); continue
    if st.st_uid != me: print('TOP', e.name, 'owner', name(st.st_uid), 'readable' if os.access(e.path, os.R_OK | os.X_OK) else 'not readable', 'NOT ENTERED', flush=True); continue
    print('TOP', e.name, 'owner', name(st.st_uid), 'ours, parts:', flush=True)
    for f in sorted(os.scandir(e.path), key=lambda f: f.name):
        if SKIP.search(f.name): print('PART a protected name, not entered'); continue
        s = f.stat(follow_symlinks=False)
        if not f.is_dir(follow_symlinks=False): print('PART', f.name, 'file', s.st_blocks * 512); continue
        if s.st_uid != me: print('PART', f.name, 'owner', name(s.st_uid), 'NOT ENTERED'); continue
        if f.name == 'womd_eval':
            for g in sorted(os.scandir(f.path), key=lambda g: g.name):
                if SKIP.search(g.name): print('PART womd_eval/ a protected name, not entered')
                elif g.path in FORBID: print('PART womd_eval/raw NOT ENTERED')
                elif g.is_dir(follow_symlinks=False): print('PART womd_eval/' + g.name, json.dumps(walk(g.path), sort_keys=True), flush=True)
                else: print('PART womd_eval/' + g.name, 'file')
            continue
        print('PART', f.name, json.dumps(walk(f.path), sort_keys=True), flush=True)
print('FREE', free(), time.strftime('%F %T'))
print('READ_OK')
PY
echo "RC $?"
