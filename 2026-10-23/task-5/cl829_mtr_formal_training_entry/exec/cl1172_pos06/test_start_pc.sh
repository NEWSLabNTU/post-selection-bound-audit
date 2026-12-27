# PC test of start_rows_241.sh and send_reserve_139.sh with stand-ins for tmux, pgrep, nvidia-smi, sleep; fcntl is missing on Windows, so the reservation runs with a stand-in module here (rehearsed on 241 with the real lock). usage: bash test_start_pc.sh NEW_FOLDER CHECK_FILE
set -u; T=$(cygpath -u "$1"); H=$(cd "$(dirname "$0")" && pwd); [ -e "$T" ] && exit 3; n=0; ok=0
case_() { n=$((n+1)); if [ "$1" = 0 ]; then ok=$((ok+1)); echo "CASE PASS $2"; else echo "CASE FAIL $2"; fi; }
X=$T/pos06; mkdir -p $X/run $T/bin $T/share/claims; cp -r $H/build_02/pos06/. $X/; cp "$2" $X/run/CHECK_PASS.json; cp $H/../mtr_133_gap_20261211/share_s34/SHARE_TABLE.txt $T/share/
printf '#!/bin/sh\n[ -e %s/ALIVE ]\n' $T > $T/bin/pgrep; printf '#!/bin/sh\necho "tmux $*" >> %s/tmux.txt; [ "$1" = new-session ] && exit 0; exit 1\n' $T > $T/bin/tmux; printf '#!/bin/sh\necho 20000\n' > $T/bin/nvidia-smi; printf '#!/bin/sh\nexit 0\n' > $T/bin/sleep
W=$(cygpath -w "$T" | sed 's/\\/\\\\\\\\/g'); cat > $T/shim.py <<'PY'
import os, sys, types
sys.modules["fcntl"] = types.SimpleNamespace(flock=lambda *a: None, LOCK_EX=1, LOCK_NB=2)
os.uname = lambda: types.SimpleNamespace(nodename="pc")
src = sys.stdin.read(); sys.argv = sys.argv[1:]
exec(compile(src, "reserve", "exec"), {"__name__": "__main__"})
PY
printf '#!/bin/sh\nshift 3; exec python "$(cygpath -w %s/shim.py)" - "$(cygpath -w "$1")" "$2" "$3" "$4" "$5"\n' $T > $T/bin/python3; chmod +x $T/bin/*; export PATH=$T/bin:$PATH
sed "s#X=/home/thsxw/mtr_formal_241/cl1138_gpu1/pos06#X=$X#" $H/start_rows_241.sh > $T/start.sh; sed "s#P=/mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212#P=$T/share#" $H/send_reserve_139.sh > $T/res.sh
awk '{print $1"__"$2"__"$3}' $T/share/SHARE_TABLE.txt | head -n 37 | while read r; do echo "133-1 133 x" > $T/share/claims/$r; done
bash -s < $T/res.sh > $T/r1 2>&1; r=$?; [ $r = 0 ] && grep -q RESERVED_ALL_EIGHT $T/r1 && [ "$(ls $T/share/claims | wc -l)" = 45 ] && [ "$(cat $T/share/claims/06__amp3_3p0m__* | grep -c '^241-')" = 8 ]; case_ $? "reservation: the eight rows of 3.0 m, 45 claims"; cat $T/r1 | cut -c1-200
bash -s < $T/res.sh > $T/r2 2>&1; [ $? != 0 ] && [ "$(ls $T/share/claims | wc -l)" = 45 ]; case_ $? "a second reservation: refused, nothing changed"
bash -s again < $T/start.sh > $T/s0 2>&1; [ $? != 0 ] && [ ! -e $T/tmux.txt -o "$(grep -c new-session $T/tmux.txt)" = 0 ]; case_ $? "again before a first start: refused"
bash -s start < $T/start.sh > $T/s1 2>&1; [ $? = 0 ] && cmp $X/ROWS.json $H/ROWS_241.json && grep -q 'new-session.*mtr06_pos_rows.*pos_queue.py.*rows ' $T/tmux.txt; case_ $? "start: the list lands with its digest, one tmux session"
bash -s start < $T/start.sh > $T/s2 2>&1; [ $? != 0 ] && [ "$(grep -c new-session $T/tmux.txt)" = 1 ]; case_ $? "a second start: refused"
touch $T/ALIVE $X/rows.log; bash -s again < $T/start.sh > $T/s3 2>&1; [ $? = 3 ] && grep -q REFUSED $T/s3; case_ $? "again while it runs: refused"
mv $T/ALIVE $T/GONE; bash -s again < $T/start.sh > $T/s4 2>&1; [ $? = 0 ] && [ "$(grep -c new-session $T/tmux.txt)" = 2 ]; case_ $? "again after a stop: started with the same list"
echo x >> $X/pkg/pos_queue.py; bash -s again < $T/start.sh > $T/s5 2>&1; [ $? != 0 ] && [ "$(grep -c new-session $T/tmux.txt)" = 2 ]; case_ $? "a changed program: refused"
echo "TEST_START_PC $ok of $n"; [ $ok = $n ]
