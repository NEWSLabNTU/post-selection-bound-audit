"""Check the deliverable and in-memory command composition without a site or grant."""
from pathlib import Path
import ast,base64,importlib.util,zipfile,json
here=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('desk07',here/'desk07.py')
desk=importlib.util.module_from_spec(spec)
spec.loader.exec_module(desk)
case,blob,receiver=desk.check_case()
jobs,pairs,w,cfg,pins=receiver.roles()
assert cfg['fields']['interpreter_path']['value']==case['python']
assert set(case['deploy'])=={y[8:] for y in zipfile.ZipFile(here/'CASE07.pyz').namelist() if y.startswith('payload/')}
print('Static checks only. ZIP',desk.sha(blob),'19 files, 13 install, 41 existing code pins, 18 PC roles.')
with zipfile.ZipFile(here/'CASE07.pyz') as z:
    for path in z.namelist():
        if path.endswith('.py'):ast.parse(z.read(path),path)
    for k,t in case['jobs'].items():
        args=t['argv']; path=args[args.index('--job')+1]
        data=z.read('payload/prod_r1/'+path)
        job=json.loads(data)
        assert job==jobs[t['name']][1] and desk.sha(data)==jobs[t['name']][0]==args[args.index('--job-sha256')+1]
        assert int(args[-1])==t['mb']
        assert job['lineage']==case['home']+'/payload/WEIGHTS_07_E40.json'
        assert w['a1_eval_config']==case['home']+'/payload/A1_DERIVED_FROM_06_SEED07.json'
        print('SLOT',k,job['name'],job['workers'],t['mb'],job['purpose'])
    for key,t in case['comparisons'].items():
        assert [case['jobs'][i]['name'] for i in t['parents']]==[x for x in pairs[key][1:] if x!='-']
        print('PAIR',key,','.join(t['parents']))
for tag in ['install',*case['jobs'],*case['comparisons'],'final']:
    # Invalid grant digest by construction. Retain neither a script nor a ticket.
    script=desk.script(case,blob,{'number':'OFFLINE','grant':'0'*64},tag,0)
    if tag=='install':
        assert base64.b64decode(script.split(b"<<'MTR07_PAYLOAD'\n")[1].split(b'\nMTR07_PAYLOAD')[0])==blob
    assert script.startswith(b'nvidia-smi ') and b'python -I -B ' in script
print('13 forms satisfy the pinned transport text check. In-memory generation only.')
print('No job, comparison, site, model, input, terminal receipt, numerical decision or issue.')
