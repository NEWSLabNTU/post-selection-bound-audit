date -Iseconds; uptime; df -BG /mnt/evo | tail -1
N=/home/thsxw/cl131/cl290_ownswap/real; cd $N; ls; for f in started done run.rc; do echo "$f: $(cat $f 2>/dev/null)"; done
tail -15 run.stderr
