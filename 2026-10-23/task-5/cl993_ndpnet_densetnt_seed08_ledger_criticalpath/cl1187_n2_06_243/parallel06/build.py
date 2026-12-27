import hashlib,base64
from pathlib import Path
p=Path(__file__).resolve().parent
j='/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243'
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
def write(n,s):
 with (p/n).open('x',newline='\n') as f:f.write(s)
r=p.parents[1]/'cl1180_n1zero243/code/runner.py'
b=p.parent/'code/switch_n2_06.sh'
assert sha(r)=='7bdb5287434469b8328818766450bcdf871784c5f1b3f7d460e6341d64558c70'
assert sha(b)=='c9eee9ec911438119868dfe3567a9922a98f8402a8e1738e632000c74a21ced3'
s=r.read_text()
line=next(l for l in s.splitlines() if l.startswith('alive ='))
s=s.replace(line,"""assert P=='N2' and C['order']==[20261006] and C['trial']==[1]
def current_n1(pid,c):
    a=c.split()
    try:
        return (Path('/proc')/str(pid)/'stat').read_text().split()[3]=='2288322' and a[a.index('--arms')+1]=='N1:0'
    except (OSError,ValueError,IndexError):return False
"""+line[:-1]+" and not current_n1(p,c)]")
s=s.replace("elif not memory_for_one_more(c[0],","elif not memory_for_one_more(c[0]-C['need_mib'],")
write('parallel_runner.py',s)
a=b.read_text().splitlines(True)
head=''.join(a[5:18]+a[21:31]).replace(' -ge "$NEED"',' -ge "$((2*NEED))"')
common="""set -eu
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
A=$J/parallel06_01
test "$(hostname)" = newslab-server243
test "$(id -un)" = thsxw
cd "$J"
echo '505b1690c35852053f81382453a479aac523da92f510cc2a536fbc255c1e16a1  SUMS
3c5157a247dd4f20e4d2530e75756339b5c1e196c616e01cf9a39394b35833d3  switch_n2_06/SUMS' | sha256sum -c -
sha256sum -c --quiet SUMS
(cd switch_n2_06;sha256sum -c --quiet SUMS)
date -Is
"""
write('takeover.sh',common+"""set +e
trap 'echo "PARALLEL_END rc=$? $(date -Is)"' EXIT
"""+head+"""
exec 9>>"$J/tmp/runner_N2.lock" || exit 26
flock -n 9 || exit 26
"$PY" -B "$J/code/runner.py" "$CFG" check || exit 25
[ "$(free_card)" -ge 16000 ] || exit 23
[ "$(df -B1 --output=avail /mnt/disk1 | tail -1)" -ge 200000000000 ] || exit 23
python3 -IB "$A/guard.py" retire || exit 54
[ ! -e "$J/YIELD" ] && [ ! -e "$W/START_OK" ] && n1_alive && code_ok || exit 54
start_check; rc=$?; log "START_CHECK rc=$rc"; [ "$rc" = 0 ] || exit "$rc"
[ ! -e "$J/YIELD" ] && n1_alive && code_ok || exit 54
flock -u 9 || exit 26
exec 9>&-
"$PY" -B "$A/parallel_runner.py" "$CFG" >> "$J/job_N2_06.log" 2>&1
exit "$?"
""")
files=['parallel_runner.py','guard.py','takeover.sh']
verify='cd "$A"\n'+''.join("echo '"+sha(p/n)+"  "+n+"' | sha256sum -c -\n" for n in files)
write('stage.sh',common+'umask 077\nmkdir "$A"\ncd "$A"\nset -C\n'+''.join("base64 -d > "+n+" <<'B64'\n"+base64.encodebytes((p/n).read_bytes()).decode()+'B64\n' for n in files)+verify+"python3 -IB guard.py\n")
write('arm.sh',common+verify+"""python3 -IB guard.py
test ! -e takeover.log
tmux new-session -d -s cl06_parallel_n2 -c "$A" 'set -C; bash takeover.sh > takeover.log 2>&1'
tmux list-panes -t cl06_parallel_n2 -F '#S #{pane_pid}'
""")
