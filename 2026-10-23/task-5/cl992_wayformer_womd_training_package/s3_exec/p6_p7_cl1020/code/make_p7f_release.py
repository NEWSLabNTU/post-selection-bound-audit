"""On the PC: the server files for the later P7 segments (code/p7f).
make_p7f_release.py code OUT_DIR                                    code folder, input gates run script (CPU, once for all seeds)
make_p7f_release.py seed OUT_DIR SS P6_MANIFEST REF_SEAL GATES_SEAL MIN_FREE_MIB FIT_EXIT   waiter config, arm script, release file and its placing script
"""
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parents[1]
BASE = H / 'code/p7f'
P6, P7 = '/mnt/evo/thsxw/womd_eval/wf_p6_cl1020', '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
GPU1 = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
INDEX = '64cd34cf4b8292fd044593a51c6f8151b08bd523408a5d69b50d73f034672a72'
CODE, GATES = P7 + '/code_p7f', P7 + '/sets/input_gates'
FLOOR = 20 * 10 ** 9
# dispatch order: the 0.1 m group first, then 0.3, 1.0 and 3.0 m
ORDER = [('N1', 0), ('N1b', 0), ('N2', 0), ('N2', 1), ('N1', 1), ('N1b', 1), ('N1', 2), ('N1b', 2), ('N1', 3), ('N1b', 3)]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def new(folder, name, data):
    with (folder / name).open('xb') as handle:
        handle.write(data)
    print(sha(data), len(data), name)


def manifest():
    files = sorted(BASE.rglob('*.py'), key=lambda f: f.relative_to(BASE).as_posix().split('/'))
    return files, b''.join(('%s  %s\n' % (sha(f.read_bytes()), f.relative_to(BASE).as_posix())).encode() for f in files)


def code(out):
    files, man = manifest()
    new(out, 'CODE_MANIFEST.sha256', man)
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w:xz') as tar:
        for name, data in [(f.relative_to(BASE).as_posix(), f.read_bytes()) for f in files] + [('CODE_MANIFEST.sha256', man)]:
            info = tarfile.TarInfo(name)
            info.size, info.mode = len(data), 0o444
            tar.addfile(info, io.BytesIO(data))
    params = json.dumps(dict(segment='input_gates', output=GATES, windows=5858, action_cache=P7 + '/action_cache', action_cache_index_sha256=INDEX,
                             min_free_disk_bytes=FLOOR, workers=8), indent=1, sort_keys=True).encode()
    new(out, 'PARAMS_INPUT_GATES.json', params)
    new(out, 'input_gates_241.sh', f"""# later P7 segments: put the code in place and run the input gates P, T, U, K over all windows. CPU, 8 processes, nice 19, no model, no GPU.
set -u
export LC_ALL=C.UTF-8
nvidia-smi
date '+%F %T %z'
df -B1 {P7}
nproc; uptime
C={CODE}
for x in $C {GATES} {P7}/params_input_gates.json; do if [ -e $x ]; then echo "STOP exists: $x"; exit 2; fi; done
mkdir $C
{PY} -I -B - <<'PY'
import io, tarfile
tarfile.open(fileobj=io.BytesIO(bytes.fromhex('{buf.getvalue().hex()}'))).extractall('{CODE}')
open('{P7}/params_input_gates.json', 'xb').write(bytes.fromhex('{params.hex()}'))
PY
( cd $C && sha256sum -c CODE_MANIFEST.sha256 && echo "{sha(man)}  CODE_MANIFEST.sha256" | sha256sum -c ) || {{ echo "STOP code differs"; exit 2; }}
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 TMPDIR=/tmp
cd {P7}
nice -n 19 ionice -c3 {PY} -B -s $C/noise_wf.py {P7}/params_input_gates.json {sha(params)}
echo "INPUT_GATES_RC $?"
cat {GATES}/HEADER.json
sha256sum {GATES}/SEAL.json {GATES}/WINDOWS.jsonl
df -B1 {P7}
date '+%F %T %z'
""".encode())


def seed(out, ss, p6_manifest, ref_seal, gates_seal, free, fit):
    number = 20261000 + int(ss)
    man = Path(p6_manifest).read_bytes()
    doc = json.loads(man)
    assert doc['seed'] == number
    rows = {r['name']: r['sha256'] for r in doc['files']}
    (ck,), (cf,) = [n for n in rows if n.startswith('checkpoint/')], [n for n in rows if n == 'configs/womd-s%d-v1-application-corrected.json' % number]
    base = dict(seed=number, device='cuda:0', windows=5858, action_cache=P7 + '/action_cache', action_cache_index_sha256=INDEX, min_free_disk_bytes=FLOOR,
                landing='%s/s%s' % (P6, ss), landing_manifest_sha256=sha(man), checkpoint=ck, checkpoint_sha256=rows[ck], config=cf, config_sha256=rows[cf])
    place = P7 + '/sets/s%s_' % ss
    first = dict(base, segment='actions', output=place + 'full_actions', reference=place + 'reference_xy30', reference_seal_sha256=ref_seal)
    both = dict(base, ledger=first['output'], ledger_seal_sha256='SEAL_OF_SEGMENT_0', input_gates=GATES, input_gates_seal_sha256=gates_seal)
    zero = dict(both, segment='zero_gates', output=place + 'zero_gates')
    sets = [dict(both, segment='positive', method=m, amplitude_index=a, output='%s%s_a%d' % (place, m, a), zero_gates=zero['output'],
                 zero_gates_seal_sha256='SEAL_OF_SEGMENT_1') for m, a in ORDER]
    _, code_manifest = manifest()
    release = json.dumps(dict(release='P7 seed %s: full action ledger, zero gates R and V, ten positive sets' % ss, seed=number,
                              code_manifest_sha256=sha(code_manifest), card=dict(rule='ours_absent_free', min_free_mib=int(free)),
                              segments=[first, zero] + sets), indent=1, sort_keys=True).encode()
    name = 'RELEASE_P7_S%s_LATER.json' % ss
    side = ('%s  %s\n' % (sha(release), name)).encode()
    new(out, name, release)
    new(out, name + '.sha256', side)
    cfg = json.dumps(dict(seed=number, gpu_uuid=GPU1, fit_exit=fit, release='%s/RELEASE/%s' % (P7, name), work='%s/waiter_s%s_later' % (P7, ss), poll_seconds=60,
                          max_polls=None, nvidia_smi='nvidia-smi', python=PY, output_root=P7 + '/sets', allow_no_process=False, sample_seconds=30),
                     indent=1, sort_keys=True).encode()
    new(out, 'WAITER_CONFIG.json', cfg)
    work = '%s/waiter_s%s_later' % (P7, ss)
    new(out, 'arm_and_place_241.sh', f"""# after the coordinator's release: place it and arm the waiter for the later P7 segments of seed {ss}; refuses existing paths
set -u
nvidia-smi
date '+%F %T %z'
df -B1 {P7}
( cd {CODE} && echo "{sha(code_manifest)}  CODE_MANIFEST.sha256" | sha256sum -c && sha256sum -c CODE_MANIFEST.sha256 ) || {{ echo "STOP code differs"; exit 2; }}
echo "{ref_seal}  {place}reference_xy30/SEAL.json" | sha256sum -c || {{ echo "STOP segment 1 seal differs"; exit 2; }}
echo "{gates_seal}  {GATES}/SEAL.json" | sha256sum -c || {{ echo "STOP input gates seal differs"; exit 2; }}
for x in {work} {work}.json {P7}/RELEASE/{name}; do if [ -e $x ]; then echo "STOP exists: $x"; exit 2; fi; done
if tmux has-session -t wfp7_s{ss}_later 2>/dev/null; then echo "STOP tmux session exists"; exit 2; fi
{PY} -I -B - <<'PY'
for path, data in (('{work}.json', '{cfg.hex()}'), ('{P7}/RELEASE/{name}', '{release.hex()}'), ('{P7}/RELEASE/{name}.sha256', '{side.hex()}')):
    open(path, 'xb').write(bytes.fromhex(data))
PY
( cd {P7}/RELEASE && sha256sum -c {name}.sha256 ) || exit 2
tmux new-session -d -s wfp7_s{ss}_later "exec env TMPDIR=/tmp PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=4 nice -n 5 {PY} -B -s {CODE}/waiter.py {work}.json {sha(cfg)}"
sleep 10
cat {work}/events.jsonl
tmux list-sessions | grep wfp7_s{ss}_later
date '+%F %T %z'
""".encode())


if __name__ == '__main__':
    target = Path(sys.argv[2])
    target.mkdir(parents=True)
    if sys.argv[1] == 'code':
        code(target)
    else:
        seed(target, *sys.argv[3:9])
