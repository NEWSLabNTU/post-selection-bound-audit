"""On the PC: make_handover_package.py OUT_DIR SEGMENT_1_WAITER_FOLDER [ALLOCATOR]  -> code manifest, hand-over config of seed 06 and the script that puts both on 241 and starts the hand-over."""
import ast
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parents[1]
B, T = H / 'code/p7g', H / 'code/handover'
P6, P7 = '/mnt/evo/thsxw/womd_eval/wf_p6_cl1020', '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PKG, WORK, CODE = P7 + '/handover_s06_package', P7 + '/handover_s06', P7 + '/code_p7g'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def new(folder, name, data):
    with (folder / name).open('xb') as handle:
        handle.write(data)
    print(sha(data), len(data), name)


def manifest():
    files = sorted(B.rglob('*.py'), key=lambda f: f.relative_to(B).as_posix().split('/'))
    return files, b''.join(('%s  %s\n' % (sha(f.read_bytes()), f.relative_to(B).as_posix())).encode() for f in files)


def gate_code():
    """The digest noise_wf.code_sha() gives in the released 16-file folder."""
    tree = ast.parse((B / 'noise_r30.py').read_bytes())
    rows = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and n.targets[0].id == 'GATED')
    return sha(json.dumps([list(r) for r in rows], ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode())


def hexes(members):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w:xz') as tar:
        for name, data in members:
            info = tarfile.TarInfo(name)
            info.size, info.mode = len(data), 0o444
            tar.addfile(info, io.BytesIO(data))
    return buf.getvalue().hex()


def config(first='waiter_s06', allocator=None):
    tool = (T / 'make_p7g_release.py').read_bytes()
    return json.dumps(dict(
        ss='06', seed=20261006, segment_1_exit='%s/%s/EXIT.json' % (P7, first), reference=P7 + '/sets/s06_reference_xy30', input_gates=P7 + '/sets/input_gates',
        input_gates_code_sha256=gate_code(), tool=PKG + '/make_p7g_release.py', tool_sha256=sha(tool), p6_manifest=P6 + '/s06/MANIFEST.json',
        p6_manifest_sha256=sha((H / 'p6_s06/MANIFEST.json').read_bytes()), fit_exit='/home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01/EXIT.json',
        context_mib=652, margin_mib=256, site=PKG + '/SITE.json' if allocator else None, work=WORK, release_out=WORK + '/release', later_waiter=P7 + '/waiter_s06_later', poll_seconds=15, max_polls=None),
        indent=1, sort_keys=True).encode()


def main(out, first, allocator=None):
    out.mkdir(parents=True)
    files, man = manifest()
    cfg = config(first, allocator)
    site = [('SITE.json', json.dumps(dict(allocator=allocator)).encode())] if allocator else []
    new(out, 'CODE_MANIFEST.sha256', man)
    new(out, 'CONFIG_SEED_06.json', cfg)
    code = hexes([(f.relative_to(B).as_posix(), f.read_bytes()) for f in files] + [('CODE_MANIFEST.sha256', man)])
    package = [(n, (T / n).read_bytes()) for n in ('handover.py', 'make_p7g_release.py')] + [('CONFIG_SEED_06.json', cfg)] + site
    sums = ''.join('%s  %s\n' % (sha(d), n) for n, d in package)
    new(out, 'deploy_and_start_handover_241.sh', f"""# after the coordinator's release: put code_p7g and the hand-over of seed 06 in place and start the hand-over in tmux; refuses existing paths
set -u
export LC_ALL=C.UTF-8
nvidia-smi
date '+%F %T %z'
df -B1 {P7}
for x in {CODE} {PKG} {WORK} {P7}/waiter_s06_later {P7}/RELEASE/RELEASE_P7_S06_LATER.json; do if [ -e $x ]; then echo "STOP exists: $x"; exit 2; fi; done
if tmux has-session -t wfp7_s06_handover 2>/dev/null; then echo "STOP tmux session exists"; exit 2; fi
mkdir {CODE} {PKG}
{PY} -I -B - <<'PY'
import io, tarfile
tarfile.open(fileobj=io.BytesIO(bytes.fromhex('{code}'))).extractall('{CODE}')
tarfile.open(fileobj=io.BytesIO(bytes.fromhex('{hexes(package)}'))).extractall('{PKG}')
PY
( cd {CODE} && echo "{sha(man)}  CODE_MANIFEST.sha256" | sha256sum -c && sha256sum -c CODE_MANIFEST.sha256 ) || {{ echo "STOP code differs"; exit 2; }}
( cd {PKG} && sha256sum -c <<'SUMS'
{sums}SUMS
) || {{ echo "STOP package differs"; exit 2; }}
tmux new-session -d -s wfp7_s06_handover "exec env TMPDIR=/tmp PYTHONDONTWRITEBYTECODE=1 nice -n 10 {PY} -B -s {PKG}/handover.py {PKG}/CONFIG_SEED_06.json {sha(cfg)}"
sleep 5
cat {WORK}/events.jsonl
tmux list-sessions | grep wfp7_s06_handover
date '+%F %T %z'
""".encode())


if __name__ == '__main__':
    main(Path(sys.argv[1]), *sys.argv[2:])
