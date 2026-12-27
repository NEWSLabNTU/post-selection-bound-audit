"""CL1017-09: derive the root-partition (r2) files of the DenseTNT 08 ledger from the delivered ones, and record the diff.

Usage (from the cl993 critical-path folder; refuses to overwrite):
  python -B dense08_ledger/tools/make_s08_scripts_r2.py <out dir> <diff record>

Why: /mnt/p5plus on 133 is being filled by others (CL1017-09). Everything the 08 ledger writes moves to a new folder N on
the root partition; inputs, the entry (entry_s08: predict_ledger_133.py unchanged), the venv, sources and numpy stay
on /mnt/p5plus, read only. The weight also goes to N (it is written at transfer time, when /mnt/p5plus may be full).
Each source is checked against its delivered digest; each substitution must match exactly once.
  run_ledger_08_root.sh      from entry_s08/run_ledger_133.sh: TMPDIR and caches, --checkpoint and --output under N
  launch08_02.sh             from launch08_01.sh: runtime folder, weight folder, free-space check and output check on N;
                             the wrapper's digest checked; argument 'dry' runs every check, a write test on N and
                             stops before anything is created or started
  read08_root.sh             from read08.sh: runtime, writer --output, ledger and free space on N
  readback08_root.sh         from dense07 readback133.sh: the ledger on N
  check_readback08_root.py   from dense07 check_readback.py: expected checkpoint path on N
  transfer08_root.py         from transfer08.py: 133 destination under N, local copies in records/transfer08_root
Written new (not derived): deploy08_root_01.sh (creates N and places the wrapper), rehearsal08_root_01.sh (CPU only).
"""
import base64, difflib, hashlib, sys
from pathlib import Path

CP = Path(__file__).resolve().parents[2]
out, diff_path = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
N = '/var/tmp/thsxw_dense08_root_20261211'
W = '/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203'
SRC = {
    'run_ledger_08_root.sh': (CP / 'dense08_ledger/entry_s08/run_ledger_133.sh', '50467547be0081e452ea91eaac6b567b13a5914d535ecaf03382e0cb88ca541c'),
    'launch08_02.sh': (CP / 'dense08_ledger/scripts/launch08_01.sh', '1f1b6e12bdb4b7f5a45427a6ea903631bcc5e6fa0029c85514d24343cf15fb2b'),
    'read08_root.sh': (CP / 'dense08_ledger/scripts/read08.sh', '1ada849dc773255fb06c1693f90a03df76d4530d71d16e16d0e0ccccb01c9ba5'),
    'readback08_root.sh': (CP / 'dense07_concurrency/scripts/readback133.sh', 'aaee06df45f24e5e611cae2e873cefd7df7f7e965c36a0c6297feb11d00f8448'),
    'check_readback08_root.py': (CP / 'dense07_concurrency/tools/check_readback.py', '15997517afd3b7a6e0f48043b4453c47d5c305e394e9c72caeff69e22b1c7430'),
    'transfer08_root.py': (CP / 'dense08_ledger/tools/transfer08.py', 'fe33e75cb4f6816af7c5e8e0af57524755e2f0bd299368f42556b5c09b504155'),
}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def derive(name, subs):
    path, want = SRC[name]
    raw = path.read_bytes()
    assert sha(raw) == want, f'{path} differs from its delivered digest'
    text = raw.decode('utf-8')
    for old, new in subs:
        assert text.count(old) == 1, (name, old[:70], text.count(old))
        text = text.replace(old, new)
    return text


files = {}
files['run_ledger_08_root.sh'] = derive('run_ledger_08_root.sh', [
    (f'W={W}\n', f'W={W}\nN={N}\n'),
    ('export TMPDIR="$W/runtime" XDG_CACHE_HOME="$W/runtime" XDG_CONFIG_HOME="$W/runtime" MPLCONFIGDIR="$W/runtime" TORCH_HOME="$W/runtime" CUDA_CACHE_PATH="$W/runtime"',
     'export TMPDIR="$N/runtime" XDG_CACHE_HOME="$N/runtime" XDG_CONFIG_HOME="$N/runtime" MPLCONFIGDIR="$N/runtime" TORCH_HOME="$N/runtime" CUDA_CACHE_PATH="$N/runtime"'),
    ('--checkpoint "$W/checkpoints/$MODEL/$SEED/$NAME"', '--checkpoint "$N/checkpoints/$MODEL/$SEED/$NAME"'),
    ('--output "$W/ledger_${MODEL}_${SEED}"', '--output "$N/ledger_${MODEL}_${SEED}"'),
])
wrap_sha = sha(files['run_ledger_08_root.sh'].encode('utf-8'))
files['launch08_02.sh'] = derive('launch08_02.sh', [
    ("# Launch the DenseTNT 20261008 main ledger on 133 GPU0, detached, as launch07.sh did for 07 (seed, weight, output\n"
     "# directory and the entry_s08 copy differ). Written by dense08_ledger/tools/make_s08_scripts.py.\n",
     "# Launch the DenseTNT 20261008 main ledger on 133 GPU0, detached, as launch07.sh did for 07 (seed, weight, output\n"
     "# directory and the entry_s08 copy differ). r2 (CL1017-09), supersedes launch08_01.sh: the runtime folder, the weight\n"
     f"# and every output are under {N} (root partition); free space is checked there. Argument 'dry': every check and a\n"
     "# write test on that folder, then stop before anything is created or started. Written by make_s08_scripts_r2.py.\n"),
    ("python3 -B - <<'PY'\n", "python3 -B - \"$@\" <<'PY'\n"),
    ("import subprocess, json, datetime, os, hashlib\n", "import subprocess, json, datetime, os, hashlib, sys, tempfile\n"),
    ("r = w / 'runtime/full_densetnt_20261008'; e = w / 'entry_s08'\n",
     f"root = Path('{N}'); r = root / 'runtime/full_densetnt_20261008'; e = w / 'entry_s08'\n"
     "DRY = sys.argv[1:] == ['dry']\n"),
    ("    assert hashlib.sha256((e / n).read_bytes()).hexdigest() == d, n\n",
     "    assert hashlib.sha256((e / n).read_bytes()).hexdigest() == d, n\n"
     f"WRAP = root / 'run_ledger_08_root.sh'; WRAP_SHA = '{wrap_sha}'\n"
     "assert hashlib.sha256(WRAP.read_bytes()).hexdigest() == WRAP_SHA, 'wrapper digest'\n"),
    ("ck = w / 'checkpoints/densetnt/20261008'\n"
     "rec = json.loads((ck / 'formal_20261008.complete.json').read_bytes())\n"
     "assert rec['epoch'] == 30 and rec['exit_code'] == 0 and rec['run']['seed'] == 20261008, rec\n"
     "weight = (ck / 'last.pt').read_bytes()\n"
     "assert hashlib.sha256(weight).hexdigest() == rec['checkpoint_sha256'] and len(weight) == rec['bytes']\n",
     "ck = root / 'checkpoints/densetnt/20261008'\n"
     "if DRY and not (ck / 'formal_20261008.complete.json').exists():\n"
     "    rec = dict(checkpoint_sha256=None); print('DRY weight and receipt not yet in', ck, '(placed by transfer08_root.py)')\n"
     "else:\n"
     "    rec = json.loads((ck / 'formal_20261008.complete.json').read_bytes())\n"
     "    assert rec['epoch'] == 30 and rec['exit_code'] == 0 and rec['run']['seed'] == 20261008, rec\n"
     "    weight = (ck / 'last.pt').read_bytes()\n"
     "    assert hashlib.sha256(weight).hexdigest() == rec['checkpoint_sha256'] and len(weight) == rec['bytes']\n"),
    ("assert apps == '', 'compute processes on the card, not launched: ' + apps\n",
     "if DRY:\n"
     "    print('DRY compute apps on the card now:', repr(apps))\n"
     "else:\n"
     "    assert apps == '', 'compute processes on the card, not launched: ' + apps\n"),
    ("v = os.statvfs(str(w)); avail = v.f_bavail * v.f_frsize\n", "v = os.statvfs(str(root)); avail = v.f_bavail * v.f_frsize\n"),
    ("assert not (w / 'ledger_densetnt_20261008').exists()\n",
     "assert not (w / 'ledger_densetnt_20261008').exists() and not (root / 'ledger_densetnt_20261008').exists()\n"
     "assert not r.exists(), 'runtime folder exists, not launched'\n"
     "if DRY:\n"
     "    with tempfile.TemporaryFile(dir=str(root / 'runtime')) as t:\n"
     "        t.write(b'x' * 1048576); t.flush(); os.fsync(t.fileno())\n"
     "    print('DRY_OK', json.dumps(dict(entry_sha256=ENTRY, wrapper=str(WRAP), wrapper_sha256=WRAP_SHA, checkpoint_dir=str(ck),\n"
     "          runtime=str(r), output=str(root / 'ledger_densetnt_20261008'), available_bytes=avail, threshold=29016860839,\n"
     "          write_test='1 MiB written and synced in ' + str(root / 'runtime'))), flush=True)\n"
     "    raise SystemExit(0)\n"),
    (f"bash {W}/entry_s08/run_ledger_133.sh densetnt 20261008 cuda:0\n", f"bash {N}/run_ledger_08_root.sh densetnt 20261008 cuda:0\n"),
    (f"> {W}/runtime/full_densetnt_20261008/exit_code.txt\n", f"> {N}/runtime/full_densetnt_20261008/exit_code.txt\n"),
    (f"date -Is > {W}/runtime/full_densetnt_20261008/finished_at.txt\n", f"date -Is > {N}/runtime/full_densetnt_20261008/finished_at.txt\n"),
    ("model='densetnt', seed=20261008, output=str(w / 'ledger_densetnt_20261008'), entry=str(e),\n",
     "model='densetnt', seed=20261008, output=str(root / 'ledger_densetnt_20261008'), entry=str(e),\n"
     "                wrapper=str(WRAP), wrapper_sha256=WRAP_SHA, disk=str(root),\n"),
])
files['read08_root.sh'] = derive('read08_root.sh', [
    ("# Read-only progress reading of the DenseTNT 20261008 ledger on 133 (derived from dense07 read133.sh; seed lists only).\n",
     "# Read-only progress reading of the DenseTNT 20261008 ledger on 133 (derived from dense07 read133.sh; seed lists only).\n"
     f"# r2 (CL1017-09), supersedes read08.sh: runtime, writer --output, ledger and free space under {N}.\n"),
    (f"W = Path('{W}')\n", f"W = Path('{W}')\nN = Path('{N}')\n"),
    ("out = dict(script='read08.sh',", "out = dict(script='read08_root.sh',"),
    ("    r = W / ('runtime/full_densetnt_%d' % seed)\n", "    r = N / ('runtime/full_densetnt_%d' % seed)\n"),
    ("output_exists=(W / ('ledger_densetnt_%d' % seed)).exists())", "output_exists=(N / ('ledger_densetnt_%d' % seed)).exists())"),
    ("arg_after(c, '--output') == str(W / ('ledger_densetnt_%d' % seed))", "arg_after(c, '--output') == str(N / ('ledger_densetnt_%d' % seed))"),
    ("v = os.statvfs(str(W))\nout['available_bytes'] = v.f_bavail * v.f_frsize\n",
     "v = os.statvfs(str(N))\nout['available_bytes'] = v.f_bavail * v.f_frsize\n"
     "v = os.statvfs(str(W))\nout['available_bytes_p5plus'] = v.f_bavail * v.f_frsize\n"),
    ("    p = W / ('ledger_densetnt_%d' % seed) / 'predictions.sqlite'\n", "    p = N / ('ledger_densetnt_%d' % seed) / 'predictions.sqlite'\n"),
    ("ledgers[s]['sqlite_bytes'] = (W / ('ledger_densetnt_%d' % s)", "ledgers[s]['sqlite_bytes'] = (N / ('ledger_densetnt_%d' % s)"),
])
files['readback08_root.sh'] = derive('readback08_root.sh', [
    ("# CPU only (CUDA_VISIBLE_DEVICES empty). Writes nothing; sends no signal; leaves no process.\n",
     "# CPU only (CUDA_VISIBLE_DEVICES empty). Writes nothing; sends no signal; leaves no process.\n"
     f"# r2 (CL1017-09) for the DenseTNT 08 ledger under {N}; otherwise as dense07 readback133.sh.\n"),
    (f"W = Path('{W}')\n", f"W = Path('{W}')\nN = Path('{N}')\n"),
    ("db = W / ('ledger_densetnt_%d' % SEED) / 'predictions.sqlite'", "db = N / ('ledger_densetnt_%d' % SEED) / 'predictions.sqlite'"),
    ("out = dict(script='readback133.sh',", "out = dict(script='readback08_root.sh',"),
])
files['check_readback08_root.py'] = derive('check_readback08_root.py', [
    ('"""Property 5, local half:', f'"""r2 (CL1017-09): the expected checkpoint path is under {N}. Otherwise dense07 check_readback.py.\nProperty 5, local half:'),
    ('sys.path.insert(0, str(Path(__file__).resolve().parent))', "sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'dense07_concurrency/tools'))"),
    ("f'/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/checkpoints/densetnt/{seed}/last.pt'", f"f'{N}/checkpoints/densetnt/{{seed}}/last.pt'"),
])
files['transfer08_root.py'] = derive('transfer08_root.py', [
    ('"""Property 1 (seed 08):', f'"""r2 (CL1017-09), supersedes transfer08.py: the 133 destination is under {N}.\nProperty 1 (seed 08):'),
    (f"DEST = '{W}/checkpoints/densetnt/20261008/'", f"DEST = '{N}/checkpoints/densetnt/20261008/'"),
    ("local = HERE.parent / 'records/transfer08'\n", "local = HERE.parent / 'records/transfer08_root'\n"),
])
wrap = files['run_ledger_08_root.sh'].encode('utf-8')
files['deploy08_root_01.sh'] = '\n'.join([
    'nvidia-smi --query-gpu=index,name,uuid,memory.used,utilization.gpu --format=csv,noheader',
    f'# CL1017-09 deploy on 133: create {N} (root partition) with runtime/ and checkpoints/densetnt/, place the wrapper',
    '# run_ledger_08_root.sh and check its digest. Starts nothing; writes nothing on /mnt/p5plus.',
    'set -eu', f'N={N}',
    'echo "START $(date -Is)"',
    'if test -e "$N"; then echo "REFUSED: $N exists"; exit 1; fi',
    'avail=$(df -B1 --output=avail /var/tmp | tail -1 | tr -d " "); echo "AVAIL_ROOT_B $avail"',
    'if [ "$avail" -lt 100000000000 ]; then echo "REFUSED: root partition below 100 GB"; exit 1; fi',
    'mkdir -m 700 "$N"; mkdir "$N/runtime" "$N/checkpoints" "$N/checkpoints/densetnt"',
    "base64 -d > \"$N/run_ledger_08_root.sh\" <<'B64'", base64.encodebytes(wrap).decode().rstrip('\n'), 'B64',
    f'echo "{sha(wrap)}  $N/run_ledger_08_root.sh" | sha256sum -c',
    'bash -n "$N/run_ledger_08_root.sh" && echo "WRAPPER_BASH_N_OK"',
    'ls -la "$N" "$N/checkpoints/densetnt"; stat -c "MODE %a %U:%G %n" "$N"',
    'df -B1 /var/tmp /mnt/p5plus',
    'echo "END $(date -Is)"', ''])
files['rehearsal08_root_01.sh'] = '\n'.join([
    'nvidia-smi --query-gpu=index,name,uuid,memory.used,utilization.gpu --format=csv,noheader',
    '# CL1017-09 dry run on 133, CPU only (CUDA hidden, nice 19, one thread): the unchanged entry_s08/predict_ledger_133.py',
    '# in its own --rehearsal mode (one window, four actions) with the 07 weight, with the wrapper\'s environment and an',
    f'# output folder under {N}. Exercises the root-partition writes (TMPDIR, caches, output, SQLite) without the card.',
    'set -u', f'W={W}', f'N={N}', 'O="$N/dryrun/rehearsal07_cpu"',
    'echo "START $(date -Is)"',
    'test -d "$N/runtime" || { echo "REFUSED: $N/runtime absent"; exit 1; }',
    'test ! -e "$O" || { echo "REFUSED: $O exists"; exit 1; }',
    'mkdir -p "$N/dryrun"',
    'export TMPDIR="$N/runtime" XDG_CACHE_HOME="$N/runtime" XDG_CONFIG_HOME="$N/runtime" MPLCONFIGDIR="$N/runtime" TORCH_HOME="$N/runtime" CUDA_CACHE_PATH="$N/runtime"',
    'export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH="$W/runtime/dense06_np1264" CUDA_VISIBLE_DEVICES=',
    'cd "$W/entry_s08"',
    'timeout --signal=TERM 900 nice -n 19 "$W/venv/bin/python" -B predict_ledger_133.py --model densetnt --seed 20261007 '
    '--checkpoint "$W/checkpoints/densetnt/20261007/last.pt" --inputs "$W/native_v1" --output "$O" --device cpu --rehearsal',
    'echo "REHEARSAL_EXIT $?"',
    'ls -la "$O"; cat "$O/receipt.json" 2>/dev/null | head -40',
    'du -sb "$N"; df -B1 /var/tmp /mnt/p5plus',
    'echo "END $(date -Is)"', ''])
out.mkdir(parents=True, exist_ok=True)
diffs = []
for name, text in files.items():
    p = out / name
    with open(p, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print(f'{sha(text.encode("utf-8"))}  {p}')
    if name in SRC:
        src = SRC[name][0].read_text(encoding='utf-8').splitlines(keepends=True)
        diffs += list(difflib.unified_diff(src, text.splitlines(keepends=True), fromfile=str(SRC[name][0].relative_to(CP)),
                                           tofile=str(p.relative_to(CP)), n=0))
with open(diff_path, 'x', encoding='utf-8', newline='\n') as f:
    f.write(''.join(diffs))
print(f'wrapper sha256 {wrap_sha}; diff lines {len(diffs)} -> {diff_path}')
