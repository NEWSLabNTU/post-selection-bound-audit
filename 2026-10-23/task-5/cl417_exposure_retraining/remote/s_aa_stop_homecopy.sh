date -Iseconds
C=/home/thsxw/cl417_exposure/ctl/reloc; P=$(cat $C/copy.pid)
if [ "$(stat -c %U /proc/$P 2>/dev/null)" = thsxw ] && tr '\0' ' ' < /proc/$P/cmdline | grep -q copy_roots_241.py; then p=$P; echo "TERM copy $p"; kill -TERM "$p"; fi
sleep 20
echo "copy_left=$(pgrep -u thsxw -f copy_roots_241.py | wc -l) rsync_left=$(pgrep -u thsxw -f 'rsync -a /home/thsxw/cl417_exposure/h5_trainorder_home/' | wc -l)"
tail -3 $C/reloc.log | cut -c1-200; cat $C/copy.failed 2>/dev/null; ls $C | grep -E 'evo_ok|done|failed' | tr '\n' ' '; echo
ls -la /mnt/evo/thsxw/cl417_exposure/h5_trainorder/train-s02-batch-0013-autobot-full
