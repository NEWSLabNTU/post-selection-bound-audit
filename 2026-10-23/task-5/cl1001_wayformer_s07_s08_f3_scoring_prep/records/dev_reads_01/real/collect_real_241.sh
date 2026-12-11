set -u
date "+NOW %F %T"
pgrep -u thsxw -af "run_real_241.sh|placebo_real.py|fde_explore.py" | grep -v pgrep || echo NO_PROCESS
echo "== REAL.rc"; cat /home/thsxw/cl1001_placebo_real_01/REAL.rc 2>/dev/null || echo NO_RC
echo "== RUN_REAL.log"; cat /home/thsxw/cl1001_placebo_real_01/RUN_REAL.log
L=/home/thsxw/cl1001_fde_explore_01/ACCESS_LOG.md; [ -e $L ] || L=/home/thsxw/cl1001_placebo_real_01/ACCESS_LOG.md; echo "== LOG_COPY $L"
echo "PREFIX_EXPECTED 02e99b2ad9f88db6e48c4f4768c2c323596235fcf024d608a6b46fdef72ca794"; echo "PREFIX_GOT $(head -c 380567 $L | sha256sum | cut -c1-64)"
echo "== SUFFIX_B64"; tail -c +380568 $L | base64 -w0; echo
for name in placebo_s06 placebo_s07 placebo_s08; do echo "== OUT $name"; cat /home/thsxw/cl1001_placebo_real_01/$name.out 2>/dev/null; done
for name in fde_s06 fde_s07 fde_s08; do echo "== OUT $name"; cat /home/thsxw/cl1001_fde_explore_01/$name.out 2>/dev/null; done
for d in /home/thsxw/cl1001_placebo_real_01/s06 /home/thsxw/cl1001_placebo_real_01/s07 /home/thsxw/cl1001_placebo_real_01/s08 /home/thsxw/cl1001_fde_explore_01/s06 /home/thsxw/cl1001_fde_explore_01/s07 /home/thsxw/cl1001_fde_explore_01/s08; do echo "== DIR $d"; ls -la $d 2>&1; for j in CHECK_SPLIT.json ACCESS.json READ_COUNTS.json SUMMARY.json; do [ -e $d/$j ] && { echo "-- $j"; cat $d/$j; echo; sha256sum $d/$j; }; done; done
sha256sum /home/thsxw/cl1001_placebo_real_01/exec/* /home/thsxw/cl1001_fde_explore_01/exec/*
echo COLLECT_END
