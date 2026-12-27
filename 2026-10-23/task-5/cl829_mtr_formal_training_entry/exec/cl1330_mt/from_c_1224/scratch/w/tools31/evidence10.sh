# scripts and texts of the reviewers of version 40, copied beside the records; no data folders
W=C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w
E=D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/records/evidence_r10
[ -e $E ] && { echo "$E exists"; exit 9; }
mkdir -p $E/programs $E/tests_and_text/o $E/last_changes
cp $W/ff10_rev1/*.py $W/ff10_rev1/*.sh $W/ff10_rev1/*.txt $E/programs/
cp $W/ff10_rev2/*.py $W/ff10_rev2/*.sh $E/tests_and_text/
cp $W/ff10_rev2/o/*.txt $E/tests_and_text/o/
cp $W/ff10_rev3/*.py $W/ff10_rev3/*.txt $E/last_changes/ 2>/dev/null
cp $W/last_change/report1.txt $E/programs/REPORT.txt
cp $W/last_change/report2.txt $E/tests_and_text/REPORT.txt
[ -e $W/last_change/report3.txt ] && cp $W/last_change/report3.txt $E/last_changes/REPORT.txt
cp $W/last_change/*.diff $E/last_changes/
du -sh $E; find $E -type f | wc -l
