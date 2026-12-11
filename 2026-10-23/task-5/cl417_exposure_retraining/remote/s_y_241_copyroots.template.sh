date -Iseconds
C=/home/thsxw/cl417_exposure/ctl/reloc
@@FILE copy_roots_241.py /home/thsxw/cl417_exposure/ctl/reloc/copy_roots_241.py
cd "$C" || exit 3
nohup setsid nice -n 19 ionice -c2 -n7 python3 -B -I "$C/copy_roots_241.py" "$C" "$C/roots.json" > "$C/copy.out" 2> "$C/copy.err" < /dev/null &
echo "pid=$!"; sleep 20; tail -3 "$C/reloc.log" | cut -c1-200; tail -c 600 "$C/copy.err"; ls -ld /mnt/evo/thsxw/cl417_exposure/h5_trainorder /mnt/evo/thsxw/cl417_exposure/h5_trainorder/*0013* 2>&1
