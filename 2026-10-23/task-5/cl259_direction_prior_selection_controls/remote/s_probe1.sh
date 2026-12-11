date -Iseconds; uptime; nproc
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
test -e /home/thsxw/cl131/cl259_dirprior && echo TARGET_EXISTS || echo target_absent_ok
ps -u thsxw -o pid,nlwp,pcpu,rss,etime,args --sort=-pcpu | grep -E "cl2[0-9][0-9]|python" | grep -v grep | cut -c1-170 | head -14
echo == cl253; ls -la /home/thsxw/cl131/cl253_swapinfo /home/thsxw/cl131/cl253_swapinfo/v1 /home/thsxw/cl131/cl253_swapinfo/v1/dry_out /home/thsxw/cl131/cl253_swapinfo/real/out
sha256sum /home/thsxw/cl131/cl253_swapinfo/v1/dry_out/* /home/thsxw/cl131/cl253_swapinfo/real/out/* /home/thsxw/cl131/cl253_swapinfo/v1/*.py /home/thsxw/cl131/cl253_swapinfo/v1/config_*.json
head -c 600 /home/thsxw/cl131/cl253_swapinfo/v1/dry_out/PER_WINDOW_s20261006.csv | head -1 | tr ',' '\n' | grep -n -E "^B\|total"
grep -E "pass1_seconds|pass2_seconds" /home/thsxw/cl131/cl253_swapinfo/real/out/RUN_CHECKS.json /home/thsxw/cl131/cl253_swapinfo/v1/dry_out/RUN_CHECKS.json
df -h /home/thsxw | tail -1; free -g | head -2
