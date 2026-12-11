set -u
date "+NOW %F %T"
pgrep -u thsxw -af "run_real_241.sh|placebo_real.py|fde_explore.py" | grep -v pgrep || echo NO_PROCESS
echo "== RUN_REAL.log"; cat /home/thsxw/cl1001_placebo_real_01/RUN_REAL.log 2>/dev/null
echo "== REAL.rc"; cat /home/thsxw/cl1001_placebo_real_01/REAL.rc 2>/dev/null || echo NO_RC
for f in /home/thsxw/cl1001_placebo_real_01/placebo_s06.out /home/thsxw/cl1001_placebo_real_01/placebo_s07.out /home/thsxw/cl1001_placebo_real_01/placebo_s08.out /home/thsxw/cl1001_fde_explore_01/fde_s06.out /home/thsxw/cl1001_fde_explore_01/fde_s07.out /home/thsxw/cl1001_fde_explore_01/fde_s08.out; do [ -e $f ] && { echo "== tail $f"; tail -c 600 $f | grep -v "^SUMMARY "; echo; }; done
echo STATUS_END
