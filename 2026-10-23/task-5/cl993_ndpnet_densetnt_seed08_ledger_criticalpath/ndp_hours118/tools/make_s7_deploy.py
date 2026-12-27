"""Generate the S7 deploy script for 118 (a bash body sent on stdin to 'bash -s' by remote118.py).

The deploy: refuses if the job folder exists or /home has under 20 GB free; installs one tar (code, the 133 entry files,
the 133 NDPNet sources) under J; checks every file's SHA-256 on the host; copies R/deps (the NDPNet training's
PYTHONPATH) to J/sources/deps and compares the two file listings' digests; then runs a CPU dry run of the N0 entry on
one window (CUDA hidden, nice 10, timeout 1200 s) and the zero-arm check on it. It launches nothing that stays running.

Every entry and source file taken from prep133/sources.tar must equal the 133 preparation manifest digest.
Usage: python -B make_s7_deploy.py <prep133 dir> <ndp_hours118/code dir> <out deploy script>   (refuses to overwrite)
"""
import base64
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

prep, code, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
manifest = json.loads((prep / 'manifest.txt').read_text(encoding='utf-8').splitlines()[0])['files']
members = []  # (name in bundle, bytes)
for name in ['n0_ledger.py', 'check_zero_arms.py', 's7_job.sh', 'first_hour_windows.txt', 'smoke_windows.txt', 'cpu_windows.txt']:
    data = (code / name).read_bytes()
    if name.endswith(('.py', '.sh')):
        assert b'\r' not in data, f'CR bytes in {name}'
    members.append((f'code/{name}', data))
with tarfile.open(prep / 'sources.tar') as t:
    for m in t.getmembers():
        if not m.isfile():
            continue
        keep_entry = m.name in ('entry/shared_actions.py', 'entry/registered_pool.py', 'entry/scenario_descriptor_set.pb', 'entry/womd_roster.py')
        keep_src = m.name.startswith(('sources/ndpnet/', 'sources/shared/'))
        if not (keep_entry or keep_src):
            continue
        data = t.extractfile(m).read()
        assert manifest.get(m.name) == hashlib.sha256(data).hexdigest(), f'{m.name} differs from the 133 manifest'
        members.append((m.name, data))
names = [n for n, _ in members]
assert len(names) == len(set(names))
n_src = sum(n.startswith('sources/') for n in names)
assert n_src == len([k for k in manifest if k.startswith(('sources/ndpnet/', 'sources/shared/'))]), n_src
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.PAX_FORMAT) as t:
    for name, data in sorted(members):
        info = tarfile.TarInfo(name)
        info.size, info.mode, info.mtime = len(data), 0o644, 1765411200
        t.addfile(info, io.BytesIO(data))
bundle = buf.getvalue()
sums = [f'{hashlib.sha256(d).hexdigest()}  {n}' for n, d in sorted(members)]
PY = '/home/thsxw/cl820/cl823/venv/bin/python'
parts = ['set -eu',
         'nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader',
         'J=/home/thsxw/ndp_hours118_20261211',
         'R=/home/thsxw/ndpnet_womd_prep_20261202',
         f'PY={PY}',
         'CK="$R/formal_06_07/20261006/epoch32.ckpt"',
         'N=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1',
         'echo "START $(date -Is)"',
         'if test -e "$J"; then echo "REFUSED: $J exists"; exit 1; fi',
         'avail=$(df -B1 --output=avail /home | tail -1); echo "AVAIL_HOME_B $avail"',
         'if [ "$avail" -lt 20000000000 ]; then echo "REFUSED: /home free space below 20 GB"; exit 1; fi',
         'mkdir "$J"',
         "base64 -d > \"$J/bundle.tar\" <<'B64'",
         base64.encodebytes(bundle).decode().rstrip('\n'),
         'B64',
         'tar -xf "$J/bundle.tar" -C "$J"',
         'cd "$J"',
         "sha256sum -c --quiet <<'SUMS'"] + sums + ['SUMS',
         f'echo "BUNDLE_FILES_OK {len(sums)} bundle_sha256 $(sha256sum bundle.tar | cut -c1-64)"',
         'cp -a "$R/deps" "$J/sources/deps"',
         'a=$(cd "$R/deps" && find . -type f -print0 | sort -z | xargs -0 sha256sum | sha256sum | cut -c1-64)',
         'b=$(cd "$J/sources/deps" && find . -type f -print0 | sort -z | xargs -0 sha256sum | sha256sum | cut -c1-64)',
         'echo "DEPS_LISTING_SHA256 source $a copy $b files $(find "$J/sources/deps" -type f | wc -l)"',
         'if [ "$a" != "$b" ]; then echo "DEPS_COPY_DIFFERS"; exit 1; fi',
         'du -sb "$J"; df -B1 /home',
         'set +e',
         'mkdir -p "$J/tmp_cpu"',
         'echo "CPU_DRYRUN_START $(date -Is)"',
         'env TMPDIR="$J/tmp_cpu" XDG_CACHE_HOME="$J/tmp_cpu" XDG_CONFIG_HOME="$J/tmp_cpu" MPLCONFIGDIR="$J/tmp_cpu" TORCH_HOME="$J/tmp_cpu" '
         'PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 N0_MAIN_ENTRY="$J/entry" N0_SOURCES="$J/sources" '
         'CUDA_VISIBLE_DEVICES= timeout --signal=TERM 1200 nice -n 10 "$PY" -B "$J/code/n0_ledger.py" --model ndpnet --seed 20261006 '
         '--checkpoint "$CK" --inputs "$N" --output "$J/cpu_dryrun" --arms main:0,N1:0,N2:0 --windows "$J/code/cpu_windows.txt" '
         '--rotate --device cpu > "$J/cpu_dryrun.log" 2>&1',
         'rc=$?',
         'echo "CPU_DRYRUN_END rc=$rc $(date -Is)"',
         'tail -25 "$J/cpu_dryrun.log"',
         'if [ "$rc" = 0 ]; then nice -n 10 "$PY" -B "$J/code/check_zero_arms.py" --run "$J/cpu_dryrun" --inputs "$N" '
         '--windows "$J/code/cpu_windows.txt" --out "$J/cpu_dryrun_check.json"; echo "CPU_CHECK_EXIT $?"; '
         'cat "$J/cpu_dryrun/timing.jsonl"; fi',
         'ls -la "$J" "$J/cpu_dryrun" 2>&1 | head -30',
         'echo "END $(date -Is)"']
body = '\n'.join(parts) + '\n'
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print(f'members {len(members)} sources {n_src} bundle_bytes {len(bundle)} bundle_sha256 {hashlib.sha256(bundle).hexdigest()}')
for s in sums:
    if s.split()[1].startswith('code/') or s.split()[1].startswith('entry/'):
        print(s)
