"""CL558 preparation only: new directory, two record names, fixture roots.

Keep all prior evidence. No execution or expectation change. P2 output labels
stay p2_r1 inside this new records directory; only the old colliding before/
after names change. Downstream scripts are copies of the saved original plan.
"""
from pathlib import Path
import ast,base64,datetime,difflib,hashlib,json
C=Path(__file__).resolve().parent; B=C.parent; OLD=B/'amendment04_revision09_cl540_prelaunch'; R=C/'records'
R.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
changes=[]
def save(p,v):
    with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(v,f,ensure_ascii=False,indent=2);f.write('\n')
def put(name,new=None,out=None):
    old=(OLD/name).read_bytes();dest=C/(out or name)
    data=old if new is None else new.encode('utf-8')
    if dest.suffix=='.py':compile(data,str(dest),'exec')
    with dest.open('xb') as f:f.write(data)
    row=dict(source=str(OLD/name),source_sha256=hashlib.sha256(old).hexdigest(),destination=str(dest),sha256=sha(dest),byte_identical=old==data)
    if old!=data:
        diff=''.join(difflib.unified_diff(old.decode('utf-8').splitlines(True),data.decode('utf-8').splitlines(True),fromfile=str(OLD/name),tofile=str(dest)))
        with (R/(dest.name+'.diff')).open('x',encoding='utf-8') as f:f.write(diff)
    changes.append(row)
assert sha(OLD/'run_p2_r1.py')=='e34e0142ef07954e151395bcf0e56a18233439327ba7e4001df3b169bfae8761'
s=(OLD/'run_p2_r1.py').read_text(encoding='utf-8')
for old,new in [('p2.before.json','p2_cl558.before.json'),('p2.after.json','p2_cl558.after.json'),('p2c540_02','p2c558_01')]:
    assert s.count(old)==1;s=s.replace(old,new)
put('run_p2_r1.py',s,'run_p2_cl558.py')
s=(OLD/'p2_r1_native_driver.py').read_text(encoding='utf-8');assert s.count('p2c540_02')==1
put('p2_r1_native_driver.py',s.replace('p2c540_02','p2c558_01'))
s=(OLD/'p2_r1_upload_and_build.py').read_text(encoding='utf-8');assert s.count('/cl540_p2_02')==1
put('p2_r1_upload_and_build.py',s.replace('/cl540_p2_02','/cl558_p2_01'))
s=(OLD/'collect_small_fixture_remote_r1.py').read_text(encoding='utf-8');assert s.count('cl540_p2_02')==1
put('collect_small_fixture_remote_r1.py',s.replace('cl540_p2_02','cl558_p2_01'))
s=(OLD/'p7_remote_case_r1.py').read_text(encoding='utf-8');assert s.count('cl540_p2_02')==1
put('p7_remote_case_r1.py',s.replace('cl540_p2_02','cl558_p2_01'))
s=(OLD/'p7_upload_and_run_r1.py').read_text(encoding='utf-8');lines=s.splitlines(True);i=next(i for i,l in enumerate(lines) if l.startswith('MEMBERS='));members=ast.literal_eval(lines[i].split('=',1)[1]);body=(C/'p7_remote_case_r1.py').read_bytes()
members['p7_remote_case.py']=dict(sha256=hashlib.sha256(body).hexdigest(),body=base64.b64encode(body).decode());lines[i]='MEMBERS='+repr(members)+'\n'
put('p7_upload_and_run_r1.py',''.join(lines))
for name in ['run_saved_local.py','collect_small_fixture_r1.py','run_p3_r1.py','p3_native_driver_r1.py','p3_upload_and_build.py','run_p5_r1.py','p5_upload_and_run.py','run_p6_query.py','p6_remote_query.py','run_p7_r1.py','P2_PLAN.txt','P3_PLAN.txt','P5_PLAN.txt','P7_PLAN.txt']:
    put(name)
# Preserve decoded embedded code for review and inventory; never execute it here.
embedded=[]
for name in ['p2_r1_upload_and_build.py','p3_upload_and_build.py','p5_upload_and_run.py','p7_upload_and_run_r1.py']:
    tree=ast.parse((C/name).read_text(encoding='utf-8'))
    entry=next(n for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='MEMBERS' for t in n.targets)); members=ast.literal_eval(entry.value)
    for rel,item in members.items():
        data=base64.b64decode(item['body']);assert hashlib.sha256(data).hexdigest()==item['sha256']
        embedded.append(dict(container=name,path=rel,sha256=item['sha256'],bytes=len(data)))
        if rel.endswith('.py'):compile(data,name+':'+rel,'exec')
save(R/'CL558_PREPARATION.json',dict(at=stamp,reason=__doc__,changes=changes,embedded=embedded,expectations_changed=False,old_run_p2_sha256=sha(OLD/'run_p2_r1.py')))
print(json.dumps(dict(saved=len(changes),embedded=len(embedded),record=str(R/'CL558_PREPARATION.json'))))
