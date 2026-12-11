date -Iseconds
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
N=/home/thsxw/cl131/cl243_prior/real; cd $N; ls; for f in started done run.rc; do echo "$f: $(cat $f 2>/dev/null)"; done
tail -25 run.stderr; grep -E "Elapsed|Maximum resident" run.time 2>/dev/null; ls -la out 2>/dev/null
sha256sum /home/thsxw/cl131/cl243_prior/v1/cl243_run.py /home/thsxw/cl131/cl243_prior/v1/cl243_core.py
