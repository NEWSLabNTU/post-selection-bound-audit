"""CL1175 section 3 item 4: the zero N2 job for 118 = main_job.sh (the approved bytes) with the replacements below; every replacement must match the given number of times. Writes code/n2zero_job.sh, new."""
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; src = (H.parent / 'dense_main118/code/main_job.sh').read_bytes().decode(); r6 = hashlib.sha256((H / 'code/n0_ledger_r6.py').read_bytes()).hexdigest()
head = src[:src.index('set -u\n')]
new_head = '''# CL1175 section 3 item 4, next job for 118 after the DenseTNT main ledger: the zero-amplitude N2 arm (gate V; S0, D, R; O is left out), three seeds, 3,150,786 forwards each, CANDIDATE. No labels, zero amplitude only.
# Entry r6 compares every row with the 118 main-ledger row as it is made and stores only rows that are not bitwise equal, so the disk takes next to nothing.
# Two processes per card, the main ledger's shards (12 per seed), seed 06 first, then 07, 08. Deletes nothing; signals nothing but its own timeout. Writes only under J.
# Usage: bash n2zero_job.sh       waits for each card's lane of the main ledger, then works       bash n2zero_job.sh check   prints the conditions, starts nothing
#   May be started again after a stop: shards with a file in done/ are skipped; each start has its own session and run folders.
# A card is taken when: the main job's log has, after its last JOB_START, "LANE_END <card> rc=0"; no process of anyone else on the card; no YIELD file. A shard starts only when the main ledger's shard is done and 8 GB are free on /
#   (worst case, no row equal: 0.9 GB a shard, 3.6 GB for the four at work). Two windows on each card first: every row must be bitwise equal, or the job stops there.
'''
t = new_head + src[len(head):]
R = [('J=/home/thsxw/dense_main118_20261214; ', 1, 'J=/home/thsxw/dense_n2zero118_20261214; M=/home/thsxw/dense_main118_20261214; '), (' C=/home/thsxw/cl1148_ctrain/full.log\n', 1, '\n'),
     ('LINE=30000000000', 1, 'LINE=8000000000'), ('; S0=/home/thsxw/dense_s0pre118_20261213/runs; D=', 1, '; D='),
     ('ENTRY=b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461', 1, f'R4=b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461; R6={r6}'), ("2026-12-15T12:00:00+08:00", 1, "2026-12-16T12:00:00+08:00"),
     ('''lane_over() { awk '/ WAIT_START resume /{on=1; s=""} on{s=s $0 "\\n"} END{printf "%s", s}' "$C" | grep -q " LANE_END $1 "; }''', 1, '''lane_over() { awk '/ JOB_START session /{on=1; s=""} on{s=s $0 "\\n"} END{printf "%s", s}' "$M/job.log" | grep -q " LANE_END $1 rc=0$"; }'''),
     ('; s0=$S0/s0_06a', 1, ''), ('; s0=$S0/s0_07', 1, ''), ('; s0=$S0/s0_08', 1, ''),
     ('run() {  # tag seed card|- windows :', 1, 'run() {  # tag seed card|- windows main-run-folder :'), ('local tag=$1 seed=$2 g=$3 w=$4 ck s0 weight', 1, 'local tag=$1 seed=$2 g=$3 w=$4 b=$5 ck weight'),
     ('"$J/code/n0_ledger_r4.py"', 1, '"$J/code/n0_ledger_r6.py"'), ('--arms main:0 --windows "$w" --device "$dev"', 1, '--arms N2:0 --equal-to "$b/main_0.sqlite" --windows "$w" --device "$dev"'),
     ('"$J/code/check_main.py" densetnt "$seed" "$o" "$w" "$s0/S0_0.sqlite" "$N/windows.jsonl" "$ENTRY" "$weight"', 1, '"$J/code/check_n2.py" "$seed" "$o" "$w" "$b" "$N/windows.jsonl" "$Z/entry" "$R6" "$R4" "$weight"'),
     ('tail -1 "$J/checks/$tag.txt" | cut -c1-900)"; return "$rc"\n', 1, 'tail -1 "$J/checks/$tag.txt" | cut -c1-900)"\n  grep -q \'"rows_not_equal": 0,\' "$J/checks/$tag.json" 2>/dev/null || log "GATE_V_HIT $tag rows not bitwise equal, see checks/$tag.json"; return "$rc"\n'),
     ('worker() {  # card number\n', 1, 'take_main() {  # seed_sNN: until the main ledger has that shard; 0 there, 7 not in 12 h, 9 halted\n  local i=0; until [ -e "$M/done/$1" ]; do halted "main shard $1" && return 9; [ $((i % 30)) = 0 ] && log "WAIT_MAIN $1"; i=$((i + 1)); [ "$i" -ge 720 ] && return 7; sleep 60; done\n}\nworker() {  # card number\n'),
     ('      take_space "$tag"; rc=$?', 1, '      take_main "$tag"; rc=$?; [ "$rc" = 0 ] || { log "MAIN rc=$rc before $tag"; return "$rc"; }\n      take_space "$tag"; rc=$?'),
     ('"$Z/shards/s$k.txt"; rc=$?', 1, '"$Z/shards/s$k.txt" "$(cut -d\' \' -f2 "$M/done/$tag")"; rc=$?'),
     ('run "card_$1_$SID" 20261006 "$2" "$Z/shards/cpu_two.txt"; rc=$?; [ "$rc" = 0 ] ||', 1, 'run "card_$1_$SID" 20261006 "$2" "$Z/shards/cpu_two.txt" "$(ls -d "$M"/runs/card_$1_*/ | tail -1 | sed \'s#/$##\')"; rc=$?; [ "$rc" = 0 ] && ! grep -q \'"rows_not_equal": 0,\' "$J/checks/card_$1_$SID.json" && rc=6; [ "$rc" = 0 ] ||'),
     ('  run "dry_$SID" 20261006 - "$Z/shards/cpu_two.txt"; rc=$?\n', 1, '''  seed_vars 20261006; CUDA_VISIBLE_DEVICES= "$PY" -B "$J/code/n0_ledger_r4.py" --model densetnt --seed 20261006 --checkpoint "$ck" --inputs "$N" --output "$J/runs/drymain_$SID" --arms main:0 --windows "$Z/shards/cpu_two.txt" --device cpu > "$J/runs/drymain_$SID.log" 2>&1; log "DRY_MAIN rc=$?"
  run "dry_$SID" 20261006 - "$Z/shards/cpu_two.txt" "$J/runs/drymain_$SID"; rc=$?
'''),
     ('  case $rc in 0|3) date -Is > "$J/done/dry"; log "DRY_OK rc=$rc (3: CPU rows are not bitwise the card\'s; keys, identity and values are good)" ;;', 1, '  case $rc in 0) date -Is > "$J/done/dry"; log "DRY_OK" ;;'),
     ('total_main.py', 1, 'total_n2.py')]
for a, n, b in R: assert t.count(a) == n, (t.count(a), a[:90]); t = t.replace(a, b)
assert '$S0' not in t and '$C"' not in t and '$ENTRY' not in t and '\r' not in t; (H / 'code/n2zero_job.sh').open('xb').write(t.encode()); print(hashlib.sha256(t.encode()).hexdigest(), len(t.splitlines()))
