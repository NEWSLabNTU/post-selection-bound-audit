"""Edits after the read-only trial 01 on 118 (dry run PASS, file audit exit 5):
  run_audited.py  the interpreter's library folder is /home/thsxw/cl820/ (venv and cl823), in the read block; byte paths are decoded
  waiter.sh       the dry run gets its temporary folders under J (torch_geometric writes a small template file into TMPDIR)"""
from pathlib import Path
H = Path(__file__).resolve().parents[1]
E = {'code/run_audited.py': [("READ = (J, NATIVE, '/home/thsxw/cl820/cl823/',", "READ = (J, NATIVE, '/home/thsxw/cl820/',"), ("LIBRARY = ('/home/thsxw/cl820/cl823/',", "LIBRARY = ('/home/thsxw/cl820/',"),
                             ("        note(reads if 'mode=ro' in str(args[0]) else writes, str(args[0]).replace('file:', '').split('?')[0])", "        p = os.fsdecode(args[0]); note(reads if 'mode=ro' in p else writes, p.replace('file:', '').split('?')[0])")],
     'code/waiter.sh': [('log "DRYRUN_START"\nenv CUDA_VISIBLE_DEVICES= ', 'log "DRYRUN_START"; T="$J/tmp_dry"; mkdir -p "$J/tmp_dry"\nenv TMPDIR="$T" XDG_CACHE_HOME="$T" XDG_CONFIG_HOME="$T" MPLCONFIGDIR="$T" TORCH_HOME="$T" CUDA_VISIBLE_DEVICES= ')],
     'tools/make_deploy.py': [("env CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 nice -n 10 /home", "T={J}/tmp_trial_{nn}; mkdir \"$T\"\nls -ld --time-style=full-iso /tmp/layers.attention_layer_AttentionLayer_propagate_*.py /tmp/torchinductor_thsxw /home/thsxw/.cache/matplotlib /home/thsxw/.config/matplotlib\nenv TMPDIR=\"$T\" XDG_CACHE_HOME=\"$T\" XDG_CONFIG_HOME=\"$T\" MPLCONFIGDIR=\"$T\" TORCH_HOME=\"$T\" CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 nice -n 10 /home"),
                              ("Prints only; starts no batch, uses no card.", "Starts no batch, uses no card; writes only its temporary folder under J.")]}
for f, ed in E.items():
    p = H / f; s = p.read_bytes().decode()
    for a, b in ed:
        assert s.count(a) == 1, (f, a, s.count(a)); s = s.replace(a, b)
    E[f] = s
for f, s in E.items():
    (H / f).write_bytes(s.encode())
print('ok')
# second group, same run of this script
E = {'code/job.sh': [('    nvidia-smi --query-gpu=index --format=csv,noheader > /dev/null && [ -z "$(apps)" ] && return 0\n', '    card_free && return 0\n'),
                     ("guard() {  # 0 go on;", "card_free() { local a; a=$(nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader) || return 1; ! echo \"$a\" | grep -q \"$GPU\"; }  # a failed query counts as busy\nguard() {  # 0 go on;")],
     'code/waiter.sh': [('"$PY" -B "$J/code/run_audited.py" - "$J/code/dryrun_abd.py"; rc=$?\n', '"$PY" -B "$J/code/run_audited.py" - "$J/code/dryrun_abd.py"; rc=$?\n[ "$rc" = 0 ] && { env TMPDIR="$T" XDG_CACHE_HOME="$T" XDG_CONFIG_HOME="$T" MPLCONFIGDIR="$T" TORCH_HOME="$T" CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 nice -n 10 "$PY" -B "$J/code/run_audited.py" - "$J/code/dryrun_dense.py"; rc=$?; }\n')],
     'tools/make_deploy.py': [('code/run_audited.py - code/dryrun_abd.py 2>&1\necho "DRYRUN_EXIT $?"\n', 'code/run_audited.py - code/dryrun_abd.py 2>&1\necho "DRYRUN_EXIT $?"\nenv TMPDIR="$T" XDG_CACHE_HOME="$T" XDG_CONFIG_HOME="$T" MPLCONFIGDIR="$T" TORCH_HOME="$T" CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B code/run_audited.py - code/dryrun_dense.py 2>&1\necho "DRYRUN_DENSE_EXIT $?"\n'),
                              ("assert len(src) == 18", "assert len(src) == 19"),
                              ('''out = {'deploy': f\'\'\'# CL1147 on 118: new folder with the scripts and window lists only. Starts nothing; refuses if the folder exists.''', '''redo = f\'\'\'# CL1147 on 118: second version of the scripts over the first (nothing was armed or started from it; bundle.tgz keeps the first).
set -eu
J={J}
echo "START $(date -Is)"; df -B1 --output=avail / | tail -1
if test -e "$J/STARTED" || test -e "$J/job.log" || test -e "$J/bundle_{nn}.tgz"; then echo "REFUSED: armed before, or this version is here"; exit 1; fi
echo "before:"; sha256sum "$J"/code/*
base64 -d > "$J/bundle_{nn}.tgz" <<'B64'
{b64}
B64
tar -xzf "$J/bundle_{nn}.tgz" -C "$J"
{check}find . -type f | sort; df -B1 --output=avail / | tail -1; tmux ls
echo "END $(date -Is)"
\'\'\'
out = {'deploy': redo if nn != '01' else f\'\'\'# CL1147 on 118: new folder with the scripts and window lists only. Starts nothing; refuses if the folder exists.''')],
     'tools/check_paths.py': [("'summary.py': [], 'dryrun_abd.py': []}", "'summary.py': [], 'dryrun_abd.py': [], 'dryrun_dense.py': []}")],
     'tools/test_scripts.py': [("    (J / 'code/expected.json').write_text(", "    shutil.copy(J / 'code/dryrun_abd.py', J / 'code/dryrun_dense.py')\n    (J / 'code/expected.json').write_text("),
                               ("\nmake('first_prints_the_changed_lines')\n", "\ndef t20():\n    C, e = make('smi_fails_later', env=dict(SI_SLEEP='1'))\n    def breaks(C):\n        while not (C / 'J/runs/a_smoke').exists(): time.sleep(0.05)\n        (C / 'smi_fails').write_text('x')\n    rc, o = go(C, e, during=breaks); case('N-2 card state cannot be read later: no new run starts', (['FAILED', 'NOT_RUN', 'FAILED'], False), (res(C), (C / 'J/runs/a_20261006_p1').exists()), [x for x in o.splitlines() if ' ITEM ' in x][:3])\n\nmake('first_prints_the_changed_lines')\n"),
                               ("for i in range(20)]:", "for i in range(21)]:")]}
for f, ed in E.items():
    p = H / f; s = p.read_bytes().decode()
    for a, b in ed:
        assert s.count(a) == 1, (f, a[:80], s.count(a)); s = s.replace(a, b)
    E[f] = s
for f, s in E.items():
    (H / f).write_bytes(s.encode())
print('ok second group')
