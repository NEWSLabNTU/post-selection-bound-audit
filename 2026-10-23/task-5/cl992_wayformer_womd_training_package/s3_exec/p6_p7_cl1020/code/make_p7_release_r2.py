"""On the PC: the waiter config, the arm script, and the release draft for seed 06 (r2: card rule of CL1020-30b).
make_p7_release_r2.py OUT_DIR MIN_FREE_MIB   Placed as RELEASE_P7_S06_R2.json with its sidecar."""
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parents[1]
P6, P7 = '/mnt/evo/thsxw/womd_eval/wf_p6_cl1020', '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
FIT = '/home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01/EXIT.json'
GPU1 = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
H5 = '5d305e6133f54e58dc0b63332fb3fa8e5263933b48b39ce8b6ecc81159992935'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True)

    def new(name, data):
        with (out / name).open('xb') as handle:
            handle.write(data)
        print(sha(data), len(data), name)

    base = H / 'code/p7_r2'
    files = sorted(base.rglob('*.py'), key=lambda f: f.relative_to(base).as_posix().split('/'))
    manifest = b''.join(('%s  %s\n' % (sha(f.read_bytes()), f.relative_to(base).as_posix())).encode() for f in files)
    new('CODE_MANIFEST.sha256', manifest)
    man = (H / 'p6_s06/MANIFEST.json').read_bytes()
    rows = {r['name']: r['sha256'] for r in json.loads(man)['files']}
    ck = [n for n in rows if n.startswith('checkpoint/')][0]
    cf = 'configs/womd-s20261006-v1-application-corrected.json'
    params = dict(segment='reference', seed=20261006, device='cuda:0', output=P7 + '/sets/s06_reference_xy30',
                  cache='/mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014/out/0.h5', cache_sha256=H5, windows=5858, batch=128,
                  landing=P6 + '/s06', landing_manifest_sha256=sha(man), checkpoint=ck, checkpoint_sha256=rows[ck],
                  config=cf, config_sha256=rows[cf], min_free_disk_bytes=20 * 10 ** 9)
    new('PREFLIGHT_PARAMS_S06.json', json.dumps(params, indent=1, sort_keys=True).encode())
    for name, card in (('R2', {'rule': 'ours_absent_free', 'min_free_mib': int(sys.argv[2])}),):
        doc = json.dumps(dict(release='CL1020-30 P7 seed 06, segment 1: formal xy30 reference', seed=20261006,
                              code_manifest_sha256=sha(manifest), card=card, segments=[params]), indent=1, sort_keys=True).encode()
        new('RELEASE_DRAFT_%s.json' % name, doc)
        new('RELEASE_DRAFT_%s.json.sha256' % name, (sha(doc) + '  RELEASE_P7_S06_R2.json\n').encode())
    cfg = json.dumps(dict(seed=20261006, gpu_uuid=GPU1, fit_exit=FIT, release=P7 + '/RELEASE/RELEASE_P7_S06_R2.json', work=P7 + '/waiter_s06_r2',
                          poll_seconds=60, max_polls=None, nvidia_smi='nvidia-smi', python=PY, output_root=P7 + '/sets', allow_no_process=False, sample_seconds=5), indent=1, sort_keys=True).encode()
    new('WAITER_CONFIG_S06_R2.json', cfg)
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w:xz') as tar:
        for name, data in [(f.relative_to(base).as_posix(), f.read_bytes()) for f in files] + [('CODE_MANIFEST.sha256', manifest)]:
            info = tarfile.TarInfo(name)
            info.size, info.mode = len(data), 0o444
            tar.addfile(info, io.BytesIO(data))
    new('arm_241.sh', f"""# arm the r2 241 GPU1 waiter for seed 06 (CL1020-30b); it only waits until the release file is in place
set -u
nvidia-smi
date '+%F %T %z'
P={P7}
C=$P/code_s06_r2
for x in $C $P/waiter_s06_r2 $P/waiter_s06_r2.json; do if [ -e $x ]; then echo "STOP exists: $x"; exit 2; fi; done
if tmux has-session -t wfp7_s06_r2 2>/dev/null; then echo "STOP tmux session exists"; exit 2; fi
if [ -e $P/RELEASE/RELEASE_P7_S06_R2.json ]; then echo "NOTE a release file is already in place"; fi
mkdir -p $P/RELEASE $P/sets
mkdir $C
{PY} -I -B - <<'PY'
import io, tarfile
tarfile.open(fileobj=io.BytesIO(bytes.fromhex('{buf.getvalue().hex()}'))).extractall('{P7}/code_s06_r2')
open('{P7}/waiter_s06_r2.json', 'xb').write(bytes.fromhex('{cfg.hex()}'))
PY
( cd $C && sha256sum -c CODE_MANIFEST.sha256 ) || {{ echo "STOP code differs"; exit 2; }}
sha256sum $C/CODE_MANIFEST.sha256 $P/waiter_s06_r2.json
tmux new-session -d -s wfp7_s06_r2 "exec env TMPDIR=/tmp PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=4 nice -n 5 {PY} -B -s $C/waiter.py $P/waiter_s06_r2.json {sha(cfg)}"
sleep 8
tmux list-sessions | grep wfp7_s06_r2
cat $P/waiter_s06_r2/events.jsonl
ps -o pid,ppid,etimes,args -C python | grep waiter.py | grep -v grep
date '+%F %T %z'
""".encode())


if __name__ == '__main__':
    main()
