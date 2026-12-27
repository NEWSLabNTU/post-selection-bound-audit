"""Builds scripts/relay118_01.sh and scripts/land241_01.sh and PLAN_DIGESTS_CL1192_01.txt. Usage: make_put.py"""
import base64, gzip, hashlib, io, json, tarfile, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; R = '/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1192_ctrain_relay'; L = '/home/thsxw/womd_recv_v1/ctrain'; h = lambda b: hashlib.sha256(b).hexdigest()
def script(name, where, W, cfg, py, first, last):
    F = {f'code/{n}': (H / 'code' / n).read_bytes().replace(b'\r', b'') for n in ('copy_ctrain.py', 'copy_verified.py', 'must_fail_ctrain.py', 'TABLE_DIGESTS_01.txt')}; F['ACCEPTANCE_PLAN_CL1192_CTRAIN.md'] = (H / 'ACCEPTANCE_PLAN_CL1192_CTRAIN.md').read_bytes(); F['config.json'] = json.dumps(cfg, indent=1).encode(); buf = io.BytesIO()
    assert h(F['code/copy_verified.py']) == '83bd12f8bac3d831bf9b3983b38070c8db34fa67f63d77e2c66499be2492a617' and h(F['code/TABLE_DIGESTS_01.txt']) == '674fc0c1ee5e0ebdfd77f055a8e56f04be7253f8a651421fa979a7829e08cbe7'
    with tarfile.open(fileobj=buf, mode='w') as t:
        for k, b in sorted(F.items()): q = tarfile.TarInfo(k); q.size = len(b); q.mode = 0o644; t.addfile(q, io.BytesIO(b))
    b64 = '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split()); sums = ''.join(f'{h(b)}  {k}\n' for k, b in sorted(F.items()))
    t = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1192 section 4 on {where}: the failure cases first, then the 18 C-train files. CPU only. Deletes nothing; prints no table value.
set -eu; D={W.rsplit('/', 1)[0]}; W={W}; test -e "$D" && {{ echo "REFUSED: $D exists"; exit 1; }}; {first}
mkdir "$D" "$W"; base64 -d > "$W/bundle.tgz" <<'B64'
{b64}
B64
tar -xzf "$W/bundle.tgz" -C "$W"; cd "$W"; sha256sum -c --quiet - <<'SUMS' && echo DIGESTS_OK
{sums}SUMS
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=; run() {{ nice -n 19 {py} -B "$@"; }}
run code/must_fail_ctrain.py "$W/test"
{last}
date -Is
'''
    (H / f'scripts/{name}').open('xb').write(t.encode()); print(h(t.encode()), name); return ''.join(f'{x}\n' for x in (f'{where}:', sums))
a = script('relay118_01.sh', '118', f'{R}/_work', dict(source='/mnt/renegade/thsxw/cl1148_ctrain/full_v1/tables', relay=R, landing=R, receipts=f'{R}/_work/receipts', digests=f'{R}/_work/code/TABLE_DIGESTS_01.txt'), '/home/thsxw/cl820/cl823/venv/bin/python', 'grep -q " /home/thsxw/labdrive_home fuse.sshfs " /proc/self/mounts || { echo REFUSED_not_mounted; exit 1; }', 'run code/copy_ctrain.py relay config.json; ls -l "$D"')
b = script('land241_01.sh', '241', f'{L}/_work', dict(source=R, relay=R, landing=L, receipts=f'{L}/_work/receipts', digests=f'{L}/_work/code/TABLE_DIGESTS_01.txt'), 'python3', f'test "$(ls {R}/_work/receipts/*.relay.json | wc -l)" = 18 || {{ echo REFUSED_relay_not_complete; exit 1; }}; df -B1 --output=avail,target /home', 'run code/copy_ctrain.py land config.json; run code/copy_ctrain.py finalize config.json; ls -l "$D"; cat "$D/LANDED_CL1192.json"; sha256sum "$D/LANDED_CL1192.json"; df -B1 --output=avail /home | tail -1')
(H / 'PLAN_DIGESTS_CL1192_01.txt').open('x', newline='\n').write(f'recorded {time.strftime("%Y-%m-%dT%H:%M:%S%z")} before the first run\n{a}{b}')
