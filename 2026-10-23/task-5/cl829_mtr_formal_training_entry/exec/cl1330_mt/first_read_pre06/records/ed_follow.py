from pathlib import Path
S = Path(__file__).resolve().parents[1] / 'site241'
t = (S / 'follow.py').read_text('utf-8')
a = "                    os.posix_fadvise(fd, 0, n, os.POSIX_FADV_WILLNEED)\n"
assert t.count(a) == 1
t = t.replace(a, "                    for at in range(0, n, 131072):       # the kernel takes no more than one readahead window per call\n                        os.posix_fadvise(fd, at, 131072, os.POSIX_FADV_WILLNEED)\n")
(S / 'follow.py').write_text(t, 'utf-8', newline='\n')
sh = '''nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
umask 077
cd /mnt/evo/thsxw/cl1346_pre06_b01
[ ! -e follow.py ]
cat > follow.py <<'PYF'
%sPYF
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
tmux -L cl1346b03 -f /dev/null new-session -d -s follow "taskset -c 9,10,12,13,14,19,20,23 nice -n 19 ionice -c 2 -n 4 $P -B -s follow.py ../cl1346_pre06_a01/KEPT_06.npz 4 601878 601880 601887 601888 601890 601891 2>&1 | tee follow.txt"
io() { awk '/^rchar/{print $2}' /proc/601878/io; }
sleep 3; a=$(io); sleep 30; b=$(io); echo "one pass reads $(( (b-a)/30000 )) KB/s, $((b/1000000)) MB so far"; cat follow.txt; date "+%%F %%T"
''' % t
(S / 'b09_follow.sh').write_text(sh, 'utf-8', newline='\n')
print('ok')
