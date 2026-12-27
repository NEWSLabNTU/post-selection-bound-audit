from pathlib import Path
import hashlib,base64
p=Path(__file__).resolve().parent
J='/mnt/p5plus/thsxw/cl1255_dense08_replay'
sha=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
pre=p.parent/'n0_entry/records/cl1255_pre01'
assert sha(pre)=='284d64b2b1f1ebd97a614d49e6ddabdcb779885070f96d46ee4d8f4c92c3457e'
names=['replay.py','run.sh','prior.json','selected.json','original.sha256']
def write(name,s):
 with (p/name).open('x',newline='\n') as f:f.write(s)
write('job.sha256',''.join(sha(p/n)+'  '+n+'\n' for n in names))
names+=['job.sha256']
common=f"""set -euo pipefail
test "$(hostname)" = newslab-server133
test "$(id -un)" = thsxw
J={J}
date -Is
"""
verify=f"""cd "$J"
echo '{sha(p/'job.sha256')}  job.sha256' | sha256sum -c -
sha256sum -c job.sha256
"""
stage=common+"""umask 077
test ! -e "$J"
mkdir "$J"
cd "$J"
set -C
"""
for n in names:
 stage+=f"base64 -d > {n} <<'ENDDATA'\n"+base64.encodebytes((p/n).read_bytes()).decode()+'ENDDATA\n'
write('stage.sh',stage+verify+'date -Is\n')
write('start.sh',common+verify+"""test ! -e job.log
test ! -e tmp
test ! -e output
if tmux has-session -t =cl1255_dense08 2>/dev/null;then exit 9;fi
nice -n 19 sha256sum -c --quiet original.sha256
echo MATCH 26315
gpu=$(nvidia-smi -i 0 --query-gpu=uuid,memory.free --format=csv,noheader,nounits)
echo "$gpu"
test "${gpu%%,*}" = GPU-d009f623-6933-aef3-659f-46d609b322b8
test "${gpu##* }" -ge 4927
date -Is
tmux new-session -d -s cl1255_dense08 -c "$J" 'set -C; bash run.sh >job.log 2>&1'
tmux list-panes -t cl1255_dense08 -F '#S #{pane_pid}'
""")
with (p/'site.tsv').open('x',newline='\n') as f:
 print('host','role','source','expected','target','before','result','evidence',sep='\t',file=f)
 for l in (p/'origin.tsv').read_text().splitlines():
  k,h,s=l.split('\t');print(133,'CL1255A',s,h,k,h,'MATCH',pre,sep='\t',file=f)
 for n in names:print(133,'CL1255A',p/n,sha(p/n),J+'/'+n,'ABSENT','PENDING',pre,sep='\t',file=f)
