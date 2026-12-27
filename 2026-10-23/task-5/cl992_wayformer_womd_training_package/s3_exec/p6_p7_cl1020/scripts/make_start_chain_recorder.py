import base64, hashlib
from pathlib import Path
D = Path(__file__).resolve().parents[1]
b = (D / 'code/observer/chain_recorder.sh').read_bytes().replace(b'\r\n', b'\n')
s = '''nvidia-smi --query-gpu=index,memory.used --format=csv
W=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
O=$W/observer_s06_later_a01
set -e
tmux has-session -t '=wfobs_s06_later' 2>/dev/null && { echo "STOP session exists"; exit 3; }
mkdir $O
echo %s | base64 -d > $O/chain_recorder.sh
echo "%s  $O/chain_recorder.sh" | sha256sum -c
bash -n $O/chain_recorder.sh
tmux new-session -d -s wfobs_s06_later "bash $O/chain_recorder.sh $W/waiter_s06_later $W/sets/s06_ $O/readings.log 432000"
sleep 5
cat $O/readings.log
tmux ls | grep -E 'wfobs|wfp7_'
echo SIZES; du -sB1 $W/sets/s06_*
echo GATES; ls -l $W/sets/s06_zero_gates; tail -n 25 $W/waiter_s06_later/console_01_zero_gates.txt | cut -c1-900
cat $W/sets/s06_zero_gates/HEADER.json | head -c 5000; echo
echo LEDGER; head -c 4000 $W/sets/s06_full_actions/HEADER.json; echo
echo POSITIVE; head -c 3500 $W/sets/s06_N1_a0/HEADER.json; echo
echo DECISIONS; awk 'NR%%4==0' $W/waiter_s06_later/decisions.jsonl | tail -n 80 | cut -c1-260
date '+%%F %%T %%z'
''' % (base64.b64encode(b).decode(), hashlib.sha256(b).hexdigest())
(D / 'scripts/start_chain_recorder_241.sh').write_bytes(s.encode())
