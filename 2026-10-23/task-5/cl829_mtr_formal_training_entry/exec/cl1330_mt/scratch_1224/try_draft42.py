"""make_draft42.py and make_page42.py on made-up receipts: once with small differences, once with a large one. Usage: <new folder>"""
import json, subprocess, sys
from hashlib import sha256
from pathlib import Path
M=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt'); R=M/'first_read_final'; N=M/'scratch_1224'
sys.path.insert(0,str(R/'code'))
import release41 as r
from store41 import wire
O=Path(sys.argv[1]); O.mkdir()
old=json.loads((N/'dress_try1/RELEASE.json').read_bytes())
facts=json.loads((R/'dress/FACTS_1.json').read_text('utf-8'))
print('keys of the made-up release', sorted(old), '| facts', sorted(facts))
free=dict(old, kind='MTR_WOMD_LABEL_FREE_PASS', code=r.manifest(R/'code'), spare_root='/mnt/evo/thsxw/mtr_womd_label_free_4_spare', science=dict(old['science'],tolerance=[1e-7,1e-10]))
for name, good in (('small',True),('large',False)):
    g=O/name; g.mkdir(); (g/'RELEASE.json').write_bytes(wire(free)); pin=sha256((g/'RELEASE.json').read_bytes()).hexdigest()
    for s in r.SEEDS:
        x=json.loads((N/('dress_try1/PRELABEL_%d.json'%s)).read_bytes()); x['release']=pin
        if not good and s==20261007: x['apart_mm']['W2']=3e-9; x['below_a_hundredth']=False
        (g/('PRELABEL_%d.json'%s)).write_bytes(wire(x))
    q=subprocess.run([sys.executable,'-B','-X','utf8',str(R/'make_draft42.py'),str(g/'RELEASE.json'),str(g),'/home/thsxw/mtr_womd_first_read_4/code',str(g/'draft.json'),str(g/'open.txt')],capture_output=True,text=True,encoding='utf-8')
    print(name,'rc',q.returncode); print(q.stdout[-900:],q.stderr[-900:])
    for n in ('delivery','watch'):
        (g/(n+'.md')).write_text('made up','utf-8'); (g/('CLAIMS_%s.txt'%n)).write_text('RESULT: PASS\n','utf-8')
    q=subprocess.run([sys.executable,'-B','-X','utf8',str(R/'make_page42.py'),*[str(g/x) for x in ('delivery.md','watch.md','draft.json')],str(g),str(g/'page.md')],capture_output=True,text=True,encoding='utf-8')
    print('page rc',q.returncode,q.stdout[-300:],q.stderr[-700:])
