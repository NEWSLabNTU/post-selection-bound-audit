set -u
umask 077
# CL999F f_03 end read of attempt a1 (read only)
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
test -f "/home/thsxw/cl999_ho7b_decision/run_a1.exit" || { echo "no exit file: not finished"; exit 4; }
pgrep -f "apply_heldout_r3.py" -a | head -4 || echo "no apply_heldout_r3.py process"
echo "exit file content: $(cat "/home/thsxw/cl999_ho7b_decision/run_a1.exit")"
echo "exit file mtime (end): $(stat -c %y "/home/thsxw/cl999_ho7b_decision/run_a1.exit")"
echo "private root mtime: $(stat -c %y "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1")"
for f in seal_manifest.json PUBLIC.json apply_error.txt; do if test -e "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1/$f"; then echo "$f: present"; else echo "$f: absent"; fi; done
if test -f "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1/PUBLIC.json"; then echo "PUBLIC.json: $(cat "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1/PUBLIC.json")"; fi
if test -f "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1/seal_manifest.json"; then
  echo "seal_manifest.json sha256 $(sha256sum -- "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1/seal_manifest.json" | cut -d" " -f1) bytes $(stat -c %s "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1/seal_manifest.json")"
  echo "== digest list of the private root (relative names)"
  (cd "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1" && find . -type f | LC_ALL=C sort | while read -r f; do printf "%s %s %s\n" "$(sha256sum -- "$f" | cut -d" " -f1)" "$(stat -c %s "$f")" "$f"; done)
fi
echo "== forbidden fragments in the open trace (counts only)"
echo "tool trace_tokens_01.py sha256 ff8d9459ff3349e87bf808cbf98c3abdc159a3e30e43e1e43d2d89a77bea0786"
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1/read.trace" <<'PYTOOL'
"""CL999F: counts of forbidden path fragments in the strace open trace (dispatch section 1 item 4). Prints counts only.

Each trace line that records an open/openat/openat2 call is classified as succeeded (return value >= 0) or failed;
for every fragment, the number of such lines whose path text (lower-cased) contains it is printed. No path is printed.
Fragments: the r3 driver's FORBIDDEN_INPUT_TOKENS (apply_heldout_r3.py lines 138-139), unchanged.
usage: python -I -B - TRACE  (script text on stdin)
"""
import re
import sys

TOKENS = ('.h5', 'truth', 'unlock', 'label', 'sealed', 'confirmation', 'judgement', 'scenario', 'real_fit',
          'cl149_seed2_usability_gate', '真值', '封存')
CALL = re.compile(r'\b(open|openat|openat2)\((.*)\)\s*=\s*(-?\d+)')

counts = {t: {'succeeded': 0, 'failed': 0} for t in TOKENS}
lines = calls = ok = 0
with open(sys.argv[1], encoding='utf-8', errors='replace') as trace:
    for line in trace:
        lines += 1
        m = CALL.search(line)
        if not m:
            continue
        calls += 1
        good = int(m.group(3)) >= 0
        ok += good
        text = m.group(2).lower()
        for t in TOKENS:
            if t in text:
                counts[t]['succeeded' if good else 'failed'] += 1
print('trace lines %d, open calls %d, succeeded %d, failed %d' % (lines, calls, ok, calls - ok))
for t in TOKENS:
    print('fragment %r: succeeded %d, failed %d' % (t, counts[t]['succeeded'], counts[t]['failed']))
PYTOOL
if test ! -e "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1/seal_manifest.json" && test -f "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1/apply_error.txt"; then
  echo "== apply_error.txt: class and frame lines only"
echo "tool error_frames_01.py sha256 438e1d885bb672bf461ef65014304b90c9e4b681346aa2bcdb9737323f480118"
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1/apply_error.txt" <<'PYTOOL'
"""CL999F: classify apply_error.txt per dispatch section 2 without printing the message text.

Prints only: the exception class name, the line number of the traceback frame in function `run` of
apply_heldout_r3.py, and the file base name and line of the raising (last) frame. The message after the class name
is never printed.
usage: python -I -B - APPLY_ERROR_TXT  (script text on stdin)
"""
import os
import re
import sys

FRAME = re.compile(r'^  File "([^"]+)", line (\d+), in (\S+)')
CLASS = re.compile(r'^([A-Za-z_][\w.]*)(:|$)')

frames, cls = [], None
with open(sys.argv[1], encoding='utf-8', errors='replace') as handle:
    for line in handle:
        m = FRAME.match(line)
        if m:
            frames.append((m.group(1), int(m.group(2)), m.group(3)))
            continue
        if not line.startswith(' ') and not line.startswith('Traceback') and line.strip():
            c = CLASS.match(line.strip())
            if c:
                cls = c.group(1)
run_lines = [n for f, n, fn in frames if fn == 'run' and os.path.basename(f) == 'apply_heldout_r3.py']
last = frames[-1] if frames else None
print('exception class: %s' % cls)
print('run frame line(s) in apply_heldout_r3.py: %s' % run_lines)
print('raising frame: %s line %s' % ((os.path.basename(last[0]), last[1]) if last else (None, None)))
if run_lines:
    print('run frame before line 648: %s' % (run_lines[-1] < 648))
PYTOOL
fi
