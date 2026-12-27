"""Third set of edits of this folder's own copies."""
from edit_lib import edit,W
edit('fixture.py',("b'import sys;sys.path.append('","b'import sys;sys.path.insert(1,'"))
p=W/'linux/smi.py';s=p.read_text()
a="if q.startswith('--query-compute-apps'):print('\\n'.join(map(str,h['apps'])))\n";assert s.count(a)==1
s=s.replace(a,"""if q.startswith('--query-compute-apps'):
    # As in the PC version: the worker that asks with gpu_uuid finds itself in the list.
    pids=h['apps']+([os.getppid()] if 'gpu_uuid' in q else [])
    for x in pids:print(', '.join({'pid':str(x),'gpu_uuid':h['uuid'],'used_gpu_memory':'6444'}[f] for f in q.split('=',1)[1].split(',')))
""").replace('import sys,json\n','import sys,os,json\n')
compile(s,'smi','exec');p.write_bytes(s.encode());print('ok')
