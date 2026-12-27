nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
taskset -pc 9,10,12,13,14,19,20,23 $$ > /dev/null; date '+%F %T'
for k in 1 2 3 4; do D=/home/thsxw/mtr_womd_first_read_$k; echo "== $D"; stat -c '%a %U %w %n' $D; ls -la --time-style=+%m-%dT%T $D | cut -c1-120; [ -d $D/code ] && echo "files of code $(ls $D/code | wc -l) parent41 $(sha256sum < $D/code/parent41.py | cut -c1-12)"; done
for k in 1 2 3; do echo "== label_free_$k"; ls /home/thsxw/mtr_womd_label_free_$k | tr '\n' ' '; ls /home/thsxw/mtr_womd_label_free_$k/root 2>&1 | head -3; done
ls -d /home/thsxw/mtr_womd_first_read_run* /mnt/evo/thsxw/mtr_womd_first_read* 2>&1 | head
