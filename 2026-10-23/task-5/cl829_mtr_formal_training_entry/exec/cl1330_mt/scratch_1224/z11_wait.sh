sleep 130
cd /d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b
R=D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final
"C:/Users/12254/AppData/Local/Programs/Python/Python39/python.exe" -B ssh_log.py 10.4.42.241 --script $R/../scratch_1224/z11_look.sh --timeout 60 > $R/records/site241/b10_watch_look3.txt 2>&1
sed -n '/== pass/,$p' $R/records/site241/b10_watch_look3.txt | cut -c1-200
grep "rc \|checks=\|FAIL" $R/records/site241/b10_watch_look3.txt | cut -c1-150
