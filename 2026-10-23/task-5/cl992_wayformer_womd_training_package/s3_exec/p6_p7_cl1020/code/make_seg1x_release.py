"""Segment 1 with the expandable_segments allocator (CL1020-34 part 2): same waiter and program bytes (folder code_s06), a new release file name, a new
waiter folder, 15 s between readings, and one environment variable on the waiter's command line, which its segment inherits.
make_seg1x_release.py OUT_DIR MIN_FREE_MIB"""
import hashlib
import json
import sys
from pathlib import Path

H = Path(__file__).resolve().parents[1]
MANIFEST = '1af7b7669f3597777890b5bd064bab827f2ce8945329aac75c22e673ae9ff076'
ALLOCATOR = 'expandable_segments:True'
SITE = dict(root='/mnt/evo/thsxw/womd_eval/wf_p7_cl1020', python='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python',
            poll_seconds=15, settle_seconds=130, session='wfp7_s06_x', manifest=MANIFEST, old_waiter='waiter_s06')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def build(release, config, free, site):
    """release, config: the documents now in force.  Returns {file name: bytes}."""
    r = site['root']
    name, work = 'RELEASE_P7_S06_X.json', r + '/waiter_s06_x'
    doc = dict(release, release='CL1020-34 P7 seed 06, segment 1: formal xy30 reference, allocator ' + ALLOCATOR, card=dict(rule='ours_absent_free', min_free_mib=int(free)))
    assert doc['code_manifest_sha256'] == site['manifest']
    new = json.dumps(doc, indent=1, sort_keys=True).encode()
    cfg = json.dumps(dict(config, release='%s/RELEASE/%s' % (r, name), work=work, poll_seconds=site['poll_seconds']), indent=1, sort_keys=True).encode()
    side = ('%s  %s\n' % (sha(new), name)).encode()
    old, out = r + '/RELEASE/RELEASE_P7_S06.json', doc['segments'][0]['output']
    script = f"""# after the coordinator's release: segment 1 of seed 06 under {ALLOCATOR}.  The first waiter's release file is moved aside first, so that
# one waiter at most can start; the output folder is a second lock: the program refuses an existing one.  No process is signalled, nothing is deleted.
set -u
nvidia-smi
date '+%F %T %z'
R={r}
C=$R/code_s06
( cd $C && echo "{site['manifest']}  CODE_MANIFEST.sha256" | sha256sum -c && sha256sum -c --quiet CODE_MANIFEST.sha256 ) || {{ echo "STOP code differs"; exit 2; }}
for x in {out} {work} {work}.json $R/RELEASE/{name} $R/RELEASE/{name}.sha256 {old}.first_waiter {old}.sha256.first_waiter; do if [ -e $x ]; then echo "STOP exists: $x"; exit 2; fi; done
if tmux has-session -t {site['session']} 2>/dev/null; then echo "STOP tmux session exists"; exit 2; fi
E=$R/{site['old_waiter']}/events.jsonl
if grep -q '"kind": "launch"' $E; then echo "STOP the first waiter has started segment 1"; exit 2; fi
mv -n {old} {old}.first_waiter && mv -n {old}.sha256 {old}.sha256.first_waiter || {{ echo "STOP the release file was not moved"; exit 2; }}
date '+MOVED ASIDE %F %T %z'
sleep {site['settle_seconds']}
if [ -e {old} ] || [ -e {out} ] || grep -q '"kind": "launch"' $E; then echo "STOP the first waiter started segment 1 meanwhile; nothing new is placed"; exit 3; fi
tail -n 1 $E | grep -q 'no release file with sidecar' || {{ echo "STOP the first waiter has not noted the missing release file"; tail -n 2 $E; exit 3; }}
tail -n 1 $E
{site['python']} -I -B - <<'PY'
open('{work}.json', 'xb').write(bytes.fromhex('{cfg.hex()}'))
PY
tmux new-session -d -s {site['session']} "exec env TMPDIR=/tmp PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=4 PYTORCH_CUDA_ALLOC_CONF={ALLOCATOR} nice -n 5 {site['python']} -B -s $C/waiter.py {work}.json {sha(cfg)}"
sleep 8
P=$({site['python']} -I -c "import json; print(json.loads(open('{work}/events.jsonl').readline())['pid'])")
tr '\\0' '\\n' < /proc/$P/environ | grep -x 'PYTORCH_CUDA_ALLOC_CONF={ALLOCATOR}' || {{ echo "STOP the allocator setting did not reach the waiter; no release is placed"; exit 3; }}
{site['python']} -I -B - <<'PY'
for p, d in (('{r}/RELEASE/{name}', '{new.hex()}'), ('{r}/RELEASE/{name}.sha256', '{side.hex()}')):
    open(p, 'xb').write(bytes.fromhex(d))
PY
( cd $R/RELEASE && sha256sum -c {name}.sha256 ) || exit 2
sleep {site['poll_seconds'] + 5}
cat {work}/events.jsonl
date '+%F %T %z'
"""
    return {name: new, name + '.sha256': side, 'WAITER_CONFIG_S06_X.json': cfg, 'switch_241.sh': script.encode()}


if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(parents=True)
    files = build(json.loads((H / 'release_s06_t/RELEASE_P7_S06.json').read_bytes()), json.loads((H / 'release_s06/WAITER_CONFIG_S06.json').read_bytes()), sys.argv[2], SITE)
    for n, b in files.items():
        with (out / n).open('xb') as handle:
            handle.write(b)
        print(sha(b), len(b), n)
