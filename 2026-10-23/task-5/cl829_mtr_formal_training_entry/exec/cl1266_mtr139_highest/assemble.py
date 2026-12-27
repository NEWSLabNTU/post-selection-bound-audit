from pathlib import Path as P
import hashlib
old=P('../cl1254_mtr139')
def read(p):return P(p).read_text(encoding='utf8')
def write(p,t):
    with P(p).open('x',encoding='utf8',newline='\n') as f:f.write(t)
def sha(p):return hashlib.sha256(P(p).read_bytes()).hexdigest()
src=read(old/'replay.py')
write('highest.py','"""CL1266, selected windows only."""\n'+src[src.index('import os'):src.index('def profile')]+src[src.index('def build'):src.index('pins=load')]+src[src.index('def get_prediction'):src.index('def reproduce')]+read('tail.py'))
base='/home/thsxw/cl1254_mtr139/'
dest='/home/thsxw/cl1266_mtr139_highest'
deps=''.join(sha(old/x)+'  '+base+x+'\n' for x in ['inputs.sha256','env.sha256','tools.sha256'])
check="""sha256sum -c - <<'PINS'
"""+deps+"""PINS
for list in inputs env tools; do
 sha256sum -c /home/thsxw/cl1254_mtr139/$list.sha256 --quiet
 echo MATCH $list
done
"""
gpu=read(old/'gpu2.sh').replace(base[:-1],dest).replace('GPU_EXIT.txt','EXIT.txt').replace('1790','3570').replace('replay.py','highest.py')
gpu=gpu[:gpu.index(' sha256sum')]+""" sha256sum -c files.sha256
 sha256sum -c selected.sha256 --quiet
"""+check+gpu[gpu.index(' test "$(nvidia'):]
write('run.sh',gpu)
files=['highest.py','draw.json','run.sh']
write('files.sha256',''.join(sha(x)+'  '+x+'\n' for x in files))
files.append('files.sha256')
pre="""set -euCo pipefail
umask 077
date -Is
D=/home/thsxw/cl1266_mtr139_highest
test ! -e "$D"
echo NEW_ROOT_ABSENT
"""+check+"""/usr/bin/python3 -IB -c "$(cat <<'CODE'
"""+read('pins.py')+"""CODE
)" <<'DRAW'
"""+read('draw.json')+"""
DRAW
mkdir "$D"
cd "$D"
"""
for x in files:
    data=read(x)
    if data.endswith('\n'):pre+="cat > "+x+" <<'FILE'\n"+data+"FILE\n"
    else:pre+="printf '%s' '"+data+"' > "+x+"\n"
pre+="""sha256sum -c - <<'MANIFEST'
"""+sha('files.sha256')+"""  files.sha256
MANIFEST
sha256sum -c files.sha256
"""+check+"""/usr/bin/python3 -IB -c "$(cat <<'CODE'
"""+read('pins.py')+"""CODE
)" < draw.json > selected.sha256
sha256sum selected.sha256
sha256sum -c selected.sha256 --quiet
date -Is
tmux new-session -d -s cl1266hi -c "$D" '/bin/bash run.sh > gpu.log 2>&1'
"""
write('stage.sh',pre)
