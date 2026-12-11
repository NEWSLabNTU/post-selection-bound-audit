date -Iseconds; uptime; nproc
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
test -e /home/thsxw/cl131/cl253_swapinfo && echo TARGET_EXISTS || echo target_absent_ok
ps -u thsxw -o pid,nlwp,pcpu,etime,args --sort=-pcpu | grep -E "cl2[0-9][0-9]|python" | grep -v grep | cut -c1-160 | head -12
echo == cl248; ls -la /home/thsxw/cl131/cl248_fwdinfo /home/thsxw/cl131/cl248_fwdinfo/v2/dry_out /home/thsxw/cl131/cl248_fwdinfo/real/out
sha256sum /home/thsxw/cl131/cl248_fwdinfo/v2/dry_out/* /home/thsxw/cl131/cl248_fwdinfo/real/out/*
echo == cl247; ls /home/thsxw/cl131/cl247_bias /home/thsxw/cl131/cl247_bias/*/ 2>/dev/null | head -60
find /home/thsxw/cl131/cl247_bias -name SUMMARY.json -exec sha256sum {} \;
echo == cl240; ls -d /home/thsxw/cl131/cl240*; find /home/thsxw/cl131/cl240* -maxdepth 3 \( -name 'SUMMARY.json' -o -name 'config*.json' -o -name 'PER_WINDOW_s*.csv' \) -exec sha256sum {} \;
echo == cl245 cfg; grep -n -E "cl240|dry" /home/thsxw/cl131/cl245_corr2/v1/config_real.json /home/thsxw/cl131/cl245_corr2/v1/config_dry.json | cut -c1-220
echo == cl247 cfg; ls /home/thsxw/cl131/cl247_bias/v*/ 2>/dev/null | head -40
df -h /home/thsxw | tail -1; free -g | head -2