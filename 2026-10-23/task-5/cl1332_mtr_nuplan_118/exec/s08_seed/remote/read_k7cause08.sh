nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
date -Is
D=/home/thsxw/mtr_eval_118_20261212/prod_r1/diag_64k7_s08_a01
if [ ! -d $D ]; then echo NO_RUN; exit 0; fi
cd $D
ls -l --time-style=long-iso
echo "== RUN.log"
cat RUN.log
for f in main.*.out control.*.out report.*.out; do if [ -f $f ]; then echo "== $f"; cat $f; fi; done
echo "== process"
ps -u thsxw -o pid,etime,rss,args | grep '[r]un_cause07' | cut -c1-160
echo READ_END
