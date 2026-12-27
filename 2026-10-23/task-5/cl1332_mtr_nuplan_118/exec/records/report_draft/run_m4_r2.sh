# usage: bash run_m4.sh FINAL_RECORD OUT     M4 over the jobs, the sent start scripts and every record of seed 07 that came back, plus the comparison of 06
X=/d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118; E=/d/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec; R=$E/eval_4090_118_20261212/records
test -e "$2" && exit 3
L=$(ls $X/jobs_w2/*_s07.json $E/cl1330_nuplan_pc_20261222/s07/unreleased/prod_s07_gpu1/prod_certificate_s07.json $X/exec/s07_r1/start/START_*.sh $X/exec/compare_s07/START_FULL_COMPARE_S07_r2.sh $X/exec/compare_s06/START_FULL_COMPARE_S06.sh $X/exec/detail_top1/START_DETAIL_TOP1.sh \
  $R/k7cause07_wait_r3_01.txt $R/s07_*.txt $R/s06_full_compare_start_01.txt | sort -u)
case "$L" in *"$(basename "$1")"*) ;; *) L="$L $1";; esac
/c/Users/12254/AppData/Local/Programs/Python/Python39/python.exe -B $X/exec/kit/check_m.py M4 $L > "$2"; echo "M4 rc $? files $(echo $L | wc -w)"
