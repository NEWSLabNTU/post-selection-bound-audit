"""supersedes build_stage_b_r2.py (never used for a real start): the watcher starts in the tmux session mtr08_resume with its input left on the terminal,
and the script reads back its process id and its first log line (CL1110 section 4, point 1).  Nothing else differs.
Write stage_b_142.sh: the release file of seed 08's resume and the start of its watcher, which starts the training.  Sends nothing.
Refuses unless the coordinator's document has the given digest and a PASS receipt, names the program and the facts digest, and OWNER_WORDS.json quotes the
owner on both points (card_returned, restart_basis), each with a record file that exists with the digest given and contains the quoted words.
usage: python -B build_stage_b_r3.py RELEASE_DOC.md ITS_SHA256 RECEIPT.txt OWNER_WORDS.json OUT.sh
OWNER_WORDS.json: {"card_returned": {"words", "said_at", "record", "record_sha256"}, "restart_basis": {the same four}}"""
import hashlib
import json
import sys
from pathlib import Path

RS = Path(__file__).resolve().parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()
doc, want, receipt, words, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), json.loads(Path(sys.argv[4]).read_bytes()), Path(sys.argv[5])
raw, rec = doc.read_bytes(), receipt.read_text(encoding='utf-8')
program, facts = sha((RS / 'tools/resume_after_stop_142.py').read_bytes()), sha((RS / 'facts/FACTS_S08_R3.json').read_bytes())
bad = []
if sha(raw) != want or not rec.rstrip().endswith('RESULT: PASS') or want not in rec:
    bad.append('release document or its receipt')
bad += ['the release document does not name ' + x for x in (program, facts) if x not in raw.decode('utf-8')]
if set(words) != {'card_returned', 'restart_basis'}:
    bad.append('the owner must be quoted on exactly two points: card_returned, restart_basis')
for n, w in words.items():
    b = Path(w['record']).read_bytes() if Path(w.get('record', '')).is_file() else b''
    if not w.get('words', '').strip() or not w.get('said_at') or sha(b) != w.get('record_sha256') or w['words'] not in b.decode('utf-8'):
        bad.append('the quoted words of %s are not in a record with that digest' % n)
if bad or out.exists():
    sys.exit('REFUSED: ' + '; '.join(bad or ['the output file exists']))
body = json.dumps({'schema': 'cl1103-mtr-resume-after-stop-release-v1', 'seed': 20261008, 'program_sha256': program, 'facts_sha256': facts, 'release_doc': doc.name,
                   'release_doc_sha256': want, 'owner_words': {n: {k: w[k] for k in ('words', 'said_at', 'record_sha256')} for n, w in words.items()}}, sort_keys=True)
text = '''nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1103 step B: STARTS the resume of seed 08 on GPU0 of 142.  Only after the coordinator's release and the owner's words that the card is back.
set -euo pipefail
umask 077
R=/tmp3/thsxw_mtr_formal
K=$R/control/cl829-mtr-nuplan-s20261008
P=$R/mtr0708_resume/package_r2_after_stop
date -Is
(cd $P && sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK)
test -z "$(nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader)"
nvidia-smi -L | grep -F 'MIG 7g.40gb     Device  0: (UUID: MIG-1f985427-c4d5-5325-8248-9d6294931ce8)'
test ! -e $K/controlled_stop.json
test ! -e $K/resume_a0002
test ! -e $R/runs/cl829-mtr-nuplan-s20261008-a0002
test ! -e $K/RELEASE_RESUME_AFTER_STOP_S08.json
W=$R/mtr0708_resume
S=mtr08_resume
test ! -e $W/state_08_r2
if tmux has-session -t "=$S" 2>/dev/null; then echo SESSION_NAME_TAKEN; exit 5; fi
printf '%%s\\n' '%s' > $K/RELEASE_RESUME_AFTER_STOP_S08.json
echo "%s  $K/RELEASE_RESUME_AFTER_STOP_S08.json" | sha256sum -c
tmux new-session -d -s $S "exec /usr/bin/python3 -I -S -B $P/tools/resume_after_stop_142.py --facts $P/facts/FACTS_S08_R3.json --facts-sha256 %s > $W/watch_08_r2_stdout.txt 2>&1"
sleep 10
echo "== read back: process id and first log line"
PID=$(tmux list-panes -t $S -F '#{pane_pid}')
echo "WATCHER_PID $PID"
tr '\\0' ' ' < /proc/$PID/cmdline; echo
L=$(head -n 1 $W/state_08_r2/watch.log)
echo "$L" | cut -c1-1500
echo "$L" | grep -q '"event": "RELEASED"'
echo "$L" | grep -q "\\"pid\\": $PID[,}]"
echo WATCHER_IN_TMUX_OK
sleep 80
tail -n 6 $W/state_08_r2/watch.log | cut -c1-600
cat $W/watch_08_r2_stdout.txt
date -Is
echo STAGE_B_DONE
''' % (body.replace("'", "'\\''"), sha((body + '\n').encode()), facts)
out.write_bytes(text.encode())
print(sha(text.encode()), out)
