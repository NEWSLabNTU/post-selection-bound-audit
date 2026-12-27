"""The two scripts that follow an approval of the rows for GPU0 of 241: send_reserve_139.sh (takes the eight rows) and start_rows_241.sh (starts them). usage: python -I -B build_start.py CHECK_PASS_SHA256"""
import hashlib, json, re, sys
from pathlib import Path
sha = lambda b: hashlib.sha256(b).hexdigest()
check = sys.argv[1]; assert re.fullmatch("[0-9a-f]{64}", check)
table = Path("../mtr_133_gap_20261211/share_s34/SHARE_TABLE.txt").read_bytes()
tab = sha(table); assert tab == "d9d693d3355884687853fe93e99e97393449fe08e02480bbf30c5be2875a7af9"
rows = [x.split() for x in table.decode().splitlines() if x.startswith("06 ")][-8:]
assert all(r[1] == "amp3_3p0m" for r in rows) and len({r[2] for r in rows}) == 8
rj = json.dumps({"rows": rows}, sort_keys=True) + "\n"
want = " ".join("__".join(r) for r in rows)
r = '''set -eu
# CL1172 section 3, on 139, once, after the approval: takes the last eight free rows of seed 06 (the whole 3.0 m set) out of the claim table of the 80 shared rows for 241, with the table's own lock.
# Writes eight small claim files and nothing else; refuses when one of the eight is taken already or fewer than two other rows of seed 06 would stay free. Deletes nothing, no signal.
umask 077; P=/mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212; cd $P; echo "RESERVE_START $(date -Iseconds) $(hostname)"
for r in WANT; do [ ! -e "claims/$r" ]; done; echo "before: $(ls claims | wc -l) claims"
python3 -I -B - $P TAB take 8 2 <<'PY'
PROGRAM
PY
for r in WANT; do grep -q '^241-[1-8] 241 ' "claims/$r"; done; echo "RESERVED_ALL_EIGHT after: $(ls claims | wc -l) claims $(date -Iseconds)"
'''.replace("WANT", want).replace("TAB", tab).replace("PROGRAM", Path("reserve_06.py").read_text(encoding="utf-8").rstrip("\n"))
Path("send_reserve_139.sh").write_bytes(r.encode())
s = '''set -eu
# CL1172 section 3, on 241, after send_reserve_139.sh said RESERVED_ALL_EIGHT: the eight rows on GPU0 in tmux, one program on the card, yielding to the multi-object WOMD run. usage: bash -s start | again
# again: the same list in the same work folder after a stop that was reported; finished rows are skipped. Deletes nothing, no signal, no labels.
umask 077; X=/home/thsxw/mtr_formal_241/cl1138_gpu1/pos06; cd $X; echo "ROWS_START $1 $(date -Iseconds)"
[ "$(sha256sum < PACKAGE_SHA256.txt | cut -d' ' -f1)" = PACK ]; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo PACKAGE_OK
[ "$(sha256sum < run/CHECK_PASS.json | cut -d' ' -f1)" = CHECK ]; echo CHECK_OF_THIS_CARD_OK
if tmux has-session -t "=mtr06_pos_rows" 2>/dev/null || pgrep -u thsxw -f "$X/pkg/pos_queue.py" > /dev/null; then echo "REFUSED it runs"; exit 3; fi
case "$1" in start) [ ! -e ROWS.json ]; printf '%s' 'ROWSJSON' > ROWS.json; echo >> ROWS.json ;; again) [ -e rows.log ] ;; *) exit 3 ;; esac
[ "$(sha256sum < ROWS.json | cut -d' ' -f1)" = ROWSSHA ]
tmux new-session -d -s mtr06_pos_rows -c $X "/usr/bin/python3 -I -B $X/pkg/pos_queue.py $X/pkg/CONFIG_POS06.json rows $X/ROWS.json ROWSSHA 2>&1 | tee -a rows.log"
sleep 45; tail -n 8 rows.log | cut -c1-300; nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader; echo "ROWS_END $(date -Iseconds)"
'''.replace("PACK)", "PACK)").replace("= PACK ", "= %s " % sha(Path("build_02/pos06/PACKAGE_SHA256.txt").read_bytes())).replace("= CHECK ", "= %s " % check).replace("ROWSJSON", rj.rstrip("\n")).replace("ROWSSHA", sha(rj.encode()))
Path("start_rows_241.sh").write_bytes(s.encode())
Path("ROWS_241.json").write_bytes(rj.encode())
for n in ("send_reserve_139.sh", "start_rows_241.sh", "ROWS_241.json", "reserve_06.py", "pos_queue.py"):
    print(sha(Path(n).read_bytes()), n)
