set -u
date "+NOW %F %T"
pgrep -u thsxw -af "test_dev_scripts_synth.py" | grep -v pgrep || echo NO_TEST_PROCESS
echo "== TEST.rc"; cat /home/thsxw/cl1001_placebo_real_01/TEST.rc 2>/dev/null || echo NO_RC
echo "== TEST_PLACEBO.out"; cat /home/thsxw/cl1001_placebo_real_01/TEST_PLACEBO.out 2>/dev/null
echo "== TEST_FDE.out"; cat /home/thsxw/cl1001_fde_explore_01/TEST_FDE.out 2>/dev/null
echo "== TEST_ACCESS_LOG.md"; cat /home/thsxw/cl1001_placebo_real_01/TEST_ACCESS_LOG.md
ls -la /home/thsxw/cl1001_placebo_real_01/test_synth_s06_01 /home/thsxw/cl1001_fde_explore_01/test_synth_s06_01 2>&1
echo READ_END
