#!/bin/bash
# Supersedes wait_night_r2.sh (kept): looks at the fourth folder, the program with every asking counted. On the PC: one look at 241 every 40 minutes until the chain says how it ended. Prints the last look. Usage: wait_night_r3.sh <looks at most> <minutes between>
cd /d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b || exit 9
D=D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/dress
for i in $(seq "$1"); do
  "C:/Users/12254/AppData/Local/Programs/Python/Python39/python.exe" -B ssh_log.py 10.4.42.241 --script $D/w18_night241.sh --timeout 60 > $D/night_last.txt 2>&1; rc=$?
  { echo "look $i rc $rc $(date '+%F %T')"; sed -n '/== chain/,$p' $D/night_last.txt; } >> $D/night_log.txt
  if [ $rc = 0 ] && grep -qE "FINISHED rc|failed|were not accepted|more than two files|is other than in|another program|case of the 60-window|without the eighth|error connecting" $D/night_last.txt; then break; fi
  sleep $(($2 * 60))
done
cat $D/night_last.txt
