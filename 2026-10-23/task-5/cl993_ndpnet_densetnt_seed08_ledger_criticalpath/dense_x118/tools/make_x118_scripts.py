"""CL1017-06: write the bash bodies for 133 (read-only row fetch) and 118 (deploy, reference build, launch).

Usage (from the cl993 critical-path folder; refuses to overwrite):
  python -B dense_x118/tools/make_x118_scripts.py fetch    <out>   133: stream the 06 ledger rows of the 95 windows (stdout)
  python -B dense_x118/tools/make_x118_scripts.py deploy   <out>   118: new folder, bundle, digest checks, CPU dry run
  python -B dense_x118/tools/make_x118_scripts.py buildref <rows sha256> <rows> <out>   118: build_ref.py, then REF_OK
  python -B dense_x118/tools/make_x118_scripts.py launch   <out>   118: start x118_job.sh detached
The deploy bundle: dense_x118/code (entry r1 n0_ledger.py, the checks, the windows, the job) and, from the 133
preparation (prep133/sources.tar), the four entry files and the DenseTNT sources, each equal to the 133 manifest digest;
the 133-built utils_cython .so is left out and the one of the 118 training (run03) is copied in on 118.
"""
import base64, hashlib, io, json, sys, tarfile
from pathlib import Path

CP = Path(__file__).resolve().parents[2]
PREP = CP.parent / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/prep133'
CODE = CP / 'dense_x118/code'
J = '/home/thsxw/dense_x118_20261211'
PY118 = '/home/thsxw/cl820/cl823/venv/bin/python'
RUN03 = '/home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03/densetnt/formal'
SO = 'native/utils_cython.cpython-310-x86_64-linux-gnu.so'
SO118_SHA = 'ed24a156c39f6b7a81c09a9a74cb7a9c2a39ed6d9548b6f220484c10fb9178e3'  # probe118_x118_01.txt (run03 listing)
CK = '/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_20261006/last.pt'
N118 = '/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1'
W133 = '/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203'
CODE_FILES = ['n0_ledger.py', 'compare_first_hour.py', 'check_zero_arms.py', 'x118_flips.py', 'build_ref.py', 'x118_job.sh',
              'first_hour_windows.txt', 'smoke_windows.txt', 'cpu_windows.txt', 'ref133_timing.jsonl']
mode, out = sys.argv[1], Path(sys.argv[-1])


def write(body):
    with open(out, 'x', encoding='utf-8', newline='\n') as f:
        f.write(body)
    print(f'wrote {out} sha256 {hashlib.sha256(body.encode()).hexdigest()}')


windows = [w.strip() for w in (CODE / 'first_hour_windows.txt').read_text().splitlines() if w.strip()]
assert len(windows) == 95 and len(set(windows)) == 95
if mode == 'fetch':
    body = '\n'.join([
        'nvidia-smi >&2',
        '# CL1017-06, read-only on 133: the 06 main-ledger rows of the 95 first-hour windows, gzip on stdout; nothing written.',
        'set -eu',
        f'W={W133}',
        'L="$W/ledger_densetnt_20261006/predictions.sqlite"',
        'echo "NOW $(date -Is)" >&2',
        'ls -l --time-style=full-iso "$L" >&2',
        "PYTHONPATH=\"$W/runtime/dense06_np1264\" CUDA_VISIBLE_DEVICES= nice -n 19 \"$W/venv/bin/python\" -B - 1>&2 <<'PY'",
        'import sys, numpy, torch',
        "print('VERSIONS_133 python', sys.version.split()[0], 'numpy', numpy.__version__, numpy.__file__, 'torch', torch.__version__,"
        " 'cuda', torch.version.cuda, 'cudnn', torch.backends.cudnn.version())",
        'PY',
        "CUDA_VISIBLE_DEVICES= nice -n 19 \"$W/venv/bin/python\" -B - \"$L\" <<'PY'",
        'import gzip, hashlib, json, sqlite3, struct, sys',
        f'wins = {json.dumps(windows)}',
        "db = sqlite3.connect(f'file:{sys.argv[1]}?mode=ro&immutable=1', uri=True)",
        "cols = 'model,seed,checkpoint_sha256,window_id,sdc_id,anchor,action,consumed_ids,outgoing,incoming,top_index,xy60,scores'",
        'h, n, per = hashlib.sha256(), 0, {}',
        "out = gzip.GzipFile(fileobj=sys.stdout.buffer, mode='wb', compresslevel=1, mtime=0)",
        'for w in wins:',
        '    k = 0',
        "    for row in db.execute(f'SELECT {cols} FROM predictions WHERE window_id=? ORDER BY action', (w,)):",
        '        head = json.dumps(list(row[:11])).encode()',
        "        rec = struct.pack('<III', len(head), len(row[11]), len(row[12])) + head + row[11] + row[12]",
        '        out.write(rec); h.update(rec); n += 1; k += 1',
        '    per[w] = k',
        'out.close(); sys.stdout.buffer.flush()',
        "print('ROWS', n, 'STREAM_SHA256', h.hexdigest(), 'WINDOWS', len(per), 'ZERO_ROW_WINDOWS', sum(v == 0 for v in per.values()),"
        " file=sys.stderr, flush=True)",
        'PY',
        'echo "END $(date -Is)" >&2', ''])
    write(body)
elif mode == 'deploy':
    manifest = json.loads((PREP / 'manifest.txt').read_text(encoding='utf-8').splitlines()[0])['files']
    members = []
    for name in CODE_FILES:
        data = (CODE / name).read_bytes()
        if name.endswith(('.py', '.sh')):
            assert b'\r' not in data, name
        members.append((f'code/{name}', data))
    with tarfile.open(PREP / 'sources.tar') as t:
        for m in t.getmembers():
            if not m.isfile():
                continue
            entry = m.name in ('entry/shared_actions.py', 'entry/registered_pool.py', 'entry/scenario_descriptor_set.pb', 'entry/womd_roster.py')
            dense = m.name.startswith('sources/densetnt/formal/') and not m.name.endswith('.so')
            if not (entry or dense):
                continue
            data = t.extractfile(m).read()
            assert manifest.get(m.name) == hashlib.sha256(data).hexdigest(), m.name
            members.append((m.name, data))
    names = [n for n, _ in members]
    assert len(names) == len(set(names))
    dense_py = sorted(n for n in names if n.startswith('sources/densetnt/formal/') and n.endswith(('.py', '.yaml'))
                      and not n.endswith('native/setup.py'))  # setup.py builds the .so; run03 holds no copy of it
    assert len(dense_py) == 9, dense_py
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.PAX_FORMAT) as t:
        for name, data in sorted(members):
            info = tarfile.TarInfo(name)
            info.size, info.mode, info.mtime = len(data), 0o644, 1765411200
            t.addfile(info, io.BytesIO(data))
    bundle = buf.getvalue()
    sums = [f'{hashlib.sha256(d).hexdigest()}  {n}' for n, d in sorted(members)]
    rel = [n[len('sources/densetnt/formal/'):] for n in dense_py]
    parts = [
        'nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader',
        '# CL1017-06 deploy on 118: new folder, bundle, digest checks, the run03 .so, a one-window CPU dry run. Launches nothing.',
        'set -eu',
        f'J={J}', f'PY={PY118}', f'RUN03={RUN03}', f'CK={CK}', f'N={N118}',
        'echo "START $(date -Is)"',
        'if test -e "$J"; then echo "REFUSED: $J exists"; exit 1; fi',
        'avail=$(df -B1 --output=avail /home | tail -1); echo "AVAIL_HOME_B $avail"',
        'if [ "$avail" -lt 20000000000 ]; then echo "REFUSED: /home free space below 20 GB"; exit 1; fi',
        'mkdir "$J" "$J/ref"',
        "base64 -d > \"$J/bundle.tar\" <<'B64'",
        base64.encodebytes(bundle).decode().rstrip('\n'),
        'B64',
        'tar -xf "$J/bundle.tar" -C "$J"',
        'cd "$J"',
        "sha256sum -c --quiet <<'SUMS'"] + sums + ['SUMS',
        f'echo "BUNDLE_FILES_OK {len(sums)} bundle_sha256 $(sha256sum bundle.tar | cut -c1-64)"',
        f'cp "$RUN03/{SO}" "$J/sources/densetnt/formal/{SO}"',
        f'echo "{SO118_SHA}  sources/densetnt/formal/{SO}" | sha256sum -c',
        'echo "--- DenseTNT sources: bundle (133 manifest) against run03 of the 118 training"',
        'for f in ' + ' '.join(rel) + '; do',
        '  a=$(sha256sum "$RUN03/$f" | cut -c1-64); b=$(sha256sum "$J/sources/densetnt/formal/$f" | cut -c1-64)',
        '  if [ "$a" = "$b" ]; then echo "SAME $f"; else echo "DIFFERS $f run03 $a bundle $b"; fi',
        'done',
        'echo "CHECKPOINT $(sha256sum "$CK")"',
        'echo "WINDOWS_JSONL $(sha256sum "$N/windows.jsonl")"',
        'set +e',
        'mkdir -p "$J/tmp_cpu"',
        'echo "CPU_DRYRUN_START $(date -Is)"',
        'env TMPDIR="$J/tmp_cpu" XDG_CACHE_HOME="$J/tmp_cpu" XDG_CONFIG_HOME="$J/tmp_cpu" MPLCONFIGDIR="$J/tmp_cpu" TORCH_HOME="$J/tmp_cpu" '
        'PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 N0_MAIN_ENTRY="$J/entry" N0_SOURCES="$J/sources" '
        'CUDA_VISIBLE_DEVICES= timeout --signal=TERM 1200 nice -n 10 "$PY" -B "$J/code/n0_ledger.py" --model densetnt --seed 20261006 '
        '--checkpoint "$CK" --inputs "$N" --output "$J/cpu_dryrun" --arms main:0,N1:0,N2:0 --windows "$J/code/cpu_windows.txt" '
        '--rotate --device cpu > "$J/cpu_dryrun.log" 2>&1',
        'rc=$?',
        'echo "CPU_DRYRUN_END rc=$rc $(date -Is)"',
        'tail -15 "$J/cpu_dryrun.log"',
        'if [ "$rc" = 0 ]; then cat "$J/cpu_dryrun/timing.jsonl"; fi',
        'du -sb "$J"; df -B1 /home /mnt/renegade',
        'echo "END $(date -Is)"', '']
    write('\n'.join(parts))
    print(f'members {len(members)} bundle_bytes {len(bundle)} bundle_sha256 {hashlib.sha256(bundle).hexdigest()}')
elif mode == 'buildref':
    want_sha, want_rows = sys.argv[2], int(sys.argv[3])
    assert len(want_sha) == 64
    write('\n'.join([
        'nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader',
        '# CL1017-06 on 118: build the 06 reference rows from the uploaded stream; REF_OK only on PASS. Launches nothing.',
        'set -u',
        f'J={J}', f'PY={PY118}',
        'echo "START $(date -Is)"',
        'sha256sum "$J/ref/ledger06_fh95_rows.gz"',
        f'CUDA_VISIBLE_DEVICES= nice -n 10 "$PY" -B "$J/code/build_ref.py" "$J/ref/ledger06_fh95_rows.gz" "$J/code/first_hour_windows.txt" '
        f'{want_sha} {want_rows} "$J/ref/ledger06_fh95.sqlite"',
        'rc=$?',
        'echo "BUILD_EXIT $rc"',
        'if [ "$rc" = 0 ]; then date -Is > "$J/ref/REF_OK"; fi',
        'ls -l "$J/ref"; df -B1 /home',
        'echo "END $(date -Is)"', '']))
elif mode == 'launch':
    write('\n'.join([
        'nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader',
        '# CL1017-06 on 118: start x118_job.sh detached (setsid nohup); refuses if the job log exists or REF_OK is absent.',
        'set -eu',
        f'J={J}',
        'echo "START $(date -Is)"',
        'test -e "$J/ref/REF_OK" || { echo "REFUSED: no REF_OK"; exit 1; }',
        'test ! -e "$J/job.log" || { echo "REFUSED: job.log exists"; exit 1; }',
        'sha256sum "$J/code/x118_job.sh"',
        'setsid nohup bash "$J/code/x118_job.sh" > "$J/job.log" 2>&1 < /dev/null &',
        'echo "JOB_PID $!"',
        'sleep 20',
        'cat "$J/job.log" | head -40',
        'ps -o pid,ppid,etime,cmd -u thsxw | grep -v grep | grep "dense_x118" || true',
        'echo "END $(date -Is)"', '']))
else:
    raise SystemExit(mode)
