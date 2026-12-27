# read-only: waits up to 9 minutes for the rehearsal's end record, then shows its console
R=/home/thsxw/wf_p7_cl1020/rehearsal_cl1162_${NN:-01}
for i in $(seq 54); do [ -e $R/DONE.txt ] && break; sleep 10; done
date '+NOW %F %T %z'; cat $R/DONE.txt 2>/dev/null || echo "NOT DONE"; cat $R/console.txt; sha256sum $R/console.txt; du -sB1 $R
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader; echo READ_OK
