nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=$HOME/cl829_mtr_scoring/site_20261225
cat $W/disp/run.sh; echo ----; cat $W/disp/run.log; echo ----; head -5 $W/disp/disp_s06.log; ls -la $W/disp $W/disp/real | cut -c1-140
grep -n "PYTHONPATH\|cl131" $W/*.sh $W/*/*.sh 2>/dev/null | cut -c1-260 | head
p=$(pgrep -u thsxw -f "rehearse_mtr.py" | head -1); tr '\0' '\n' < /proc/$p/environ | grep "^PYTHON\|^OMP\|^OPENBLAS\|^MKL"
echo C23_END
