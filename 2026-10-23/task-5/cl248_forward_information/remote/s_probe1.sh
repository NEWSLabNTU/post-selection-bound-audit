date -Iseconds; uptime; nproc
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
test -e /home/thsxw/cl131/cl248_fwdinfo && echo TARGET_EXISTS || echo target_absent_ok
ps -u thsxw -o pid,nlwp,pcpu,etime,args --sort=-pcpu | grep -E "cl24[0-9]|python" | grep -v grep | cut -c1-200 | head -12
sha256sum /home/thsxw/cl131/cl245_corr2/v1/dry_out/SUMMARY.json /home/thsxw/cl131/cl245_corr2/real/out/SUMMARY.json
