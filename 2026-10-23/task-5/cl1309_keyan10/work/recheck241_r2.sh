set -eu
date -Is
hostname
test "$(hostname)" = newslab-server-241
uptime -s
cd /home/thsxw/cl1286_mtr06_gpu0
test "$(pwd -P)" = /home/thsxw/cl1286_mtr06_gpu0
sha256sum run86.sh produce86.py downstream.py sample_HC.json pre84.sh
nvidia-smi -i 0 --query-gpu=uuid,driver_version --format=csv
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv
grep -nE '^(C_PROGRESS|C_END |C_VERIFIED |INTERRUPTED |STOP )' run.log |tail -3
if test -f EXIT.txt;then cat EXIT.txt;else echo NO_EXIT;fi
/usr/bin/python3 -IB - <<'ADMIN'
import os,stat,re
def need(ok):
    if not ok:raise ValueError('inconsistent checkpoint metadata')
for d in ['commits','pieces','certificate','certificate/w','diagnostics']:
    need(stat.S_ISDIR(os.lstat(d).st_mode))
def rows(folder,pat):
    files=sorted(os.listdir(folder))
    need(all(re.fullmatch(pat,n) for n in files))
    if folder!='certificate/w':need(files==['%04d.json'%k for k in range(len(files))])
    return files
def obj(path):
    s=os.lstat(path)
    need(stat.S_ISREG(s.st_mode) and s.st_size>0)
    return (s.st_dev,s.st_ino)
c=rows('commits',r'\d{4}\.json')
f=rows('certificate/w',r'[0-9a-f]{24}\.npz')
d=rows('diagnostics',r'\d{4}\.json')
obj('certificate/RUN_IDENTITY.json')
obj('certificate/HEADER.json')
obj('formal_pins.json')
pieces={obj('pieces/'+n) for n in os.listdir('pieces') if os.lstat('pieces/'+n).st_size>0}
for folder,files in [('commits',c),('certificate/w',f),('diagnostics',d)]:
    nodes={obj(folder+'/'+n) for n in files}
    print(folder,len(files),'unique_nonempty',len(nodes),'backed_by_pieces',len(nodes & pieces))
    need(len(nodes)==len(files) and nodes<=pieces)
print('metadata_only',len(rows('commits',r'\d{4}\.json')),len(rows('diagnostics',r'\d{4}\.json')))
ADMIN
date -Is
