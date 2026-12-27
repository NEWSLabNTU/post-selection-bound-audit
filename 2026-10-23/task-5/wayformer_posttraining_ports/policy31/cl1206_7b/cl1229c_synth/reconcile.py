"""PC evidence reconciliation. No host commands, no entry imports."""
from pathlib import Path as P
import json,hashlib,datetime,difflib
Z=P(__file__).resolve().parent
L=Z.parents[3]/'cl131_post_seed2_tools/phase_b/ssh_log'
R='/home/thsxw/cl788/cl1229c_synth/'
def h(b):return hashlib.sha256(b).hexdigest()
def j(p):return json.loads(p.read_bytes())
def canon(o,sort=True):return (json.dumps(o,sort_keys=sort,separators=(',',':'))+'\n').encode()
def put(n,data):
    with (Z/n).open('xb') as f:f.write(data)
    print(n,h(data))
ev={}
def logged(n,script):
    folder=L/(str(n)+'_10.4.42.241')
    m=j(folder/'meta.json')
    assert m['rc']==0 and m['host']=='10.4.42.241' and m['n']==n
    assert m['request_sha256']==h((Z/script).read_bytes())
    out=(folder/'stdout.txt').read_bytes()
    assert h(out)==m['stdout_sha256'] and h(b'')==m['stderr_sha256']==h((folder/'stderr.txt').read_bytes())
    ev[n]=dict(m,metadata=str(folder/'meta.json'),metadata_sha=h((folder/'meta.json').read_bytes()))
    return out.decode().splitlines()
a=logged(9063,'place.sh');b=logged(9064,'run.sh')
partial=logged(9065,'collect.sh');c=logged(9066,'collect.sh')
assert partial[0]=='PENDING' and a[-1]=='PLACED' and b[-1]=='DISPATCHED'
land=j(Z/'landing.json')
assert len(land)==len(set(t['target'] for t in land))==57
for row in land:
    name=row['target'][len(R):]
    assert row['target']==R+name and h(P(row['local']).read_bytes())==row['expected']
    assert h(P(row['source']).read_bytes())==row['source_sha256']
    assert a.count('PRE '+name+' MISSING')==1
    for label,lines in [('landed',a),('before_run',b)]:
        (match,)=[l.split() for l in lines if l.startswith('CHECK '+name+' ')]
        assert match[2:]==[row['expected'],'0600']
        row[label]=match[2]
    row.update(state='MATCH',pre='MISSING',mode='0600')
platform=j(Z/'package/platform.json')
def deps(lines):
    return [s.split(' ',1)[1].rsplit(' ',1) for s in lines if s.startswith(('PACKAGE ','EXE '))]
initial=deps(a);current=deps(b)
expected=platform['packages']+[["Python",platform["python"][1],platform["python"][2]]]
assert len(initial)==len(current)==len(expected)==167 and initial==current
runtime=[]
for (path,val),(path2,val2),(n,v,d) in zip(initial,current,expected):
    assert val==d and path.startswith('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/')
    runtime.append(dict(source=str(Z/'package/platform.json'),name=n,version=v,target=path,expected=d,pre=val,before_run=val2,state='MATCH',placed=False))
priv,=[t for t in a if t.startswith('PRIVATE ')]
assert priv.startswith('PRIVATE '+R.rstrip('/')+' 0700 ')
result,rh,raw=c[0].split(' ',2)
assert result=='RESULT' and rh==h((raw+'\n').encode())
audit=('\n'.join(c[2:-1])+'\n').encode()
assert c[1]=='AUDIT '+h(audit)
allrows=json.loads(raw)
assert allrows['status']=='PASS' and len(allrows['cases'])==3
pair=allrows['pair']
assert pair['status']=='SYNTHETIC_PASS' and pair['sha_equal'] and pair['exact_bytes_equal']
assert pair['manifest']==platform['manifest']==h((Z/'success.manifest.sha256').read_bytes())
assert platform['branch_manifest']==h((Z/'branch.manifest.sha256').read_bytes())
files={'summary.json':(raw+'\n').encode(),'audit.txt':audit}
fields='schema entry_version launch_id system status exit_status code_manifest_sha256 binding_sha256 input_sha256 h5_sha256 fold_counts_days_recordings_windows_replaceable p10_to_p3_fallbacks nonfinite_flag n6_1se_m handoff_sha256 receipt_utc'.split()
def receipt(obs,tag):
    r=obs['receipt']
    assert set(r)==set(fields) and r['launch_id']==tag
    y={k:r[k] for k in fields}
    y['input_sha256']={k:r['input_sha256'][k] for k in 'features_manifest folds_csv ledger_header ledger_index cache_index eval_window_list'.split()}
    assert r==y
    buf=canon(y,False)
    assert h(buf)==obs['receipt_sha256']
    files[tag+'_receipt.json']=buf
    return r
for case,tag in zip(allrows['cases'],('nf','unknown','bad')):
    nf=1 if tag=='nf' else None
    r=receipt(case,tag)
    assert case['decoded']==(None if tag=='bad' else ['FAILED',nf])
    assert r['exit_status']==case['exit']==3 and r['system']==20261230 and r['status']=='FAILED'
    assert r['nonfinite_flag']==nf and r['code_manifest_sha256']==platform['branch_manifest']
    assert all(r[fields[k]] is None for k in [9,10,11,13,14])
    assert case['pending_create_events']==1 and case['disposal_events']==[] and case['first_eligible_slot'] and case['not_early']
    assert case['public_mode']=='0444'
    stamp=int(datetime.datetime.fromisoformat(r['receipt_utc'][:-1]+'+00:00').timestamp())
    assert stamp==case['launch_second']+2+2*case['slot_index']
    assert ('CASE_ACCEPT '+tag+' '+case['receipt_sha256']) in audit.decode().splitlines()
A,B=pair['runs']
assert A['normalized']==B['normalized'] and [k for k in A['receipt'] if A['receipt'][k]!=B['receipt'][k]]==['launch_id','receipt_utc']
for obs,tag in zip((A,B),('trial_A','trial_B')):
    r=receipt(obs,tag)
    assert r['system']==20261229 and r['status']=='SUCCESS' and r['exit_status']==0 and not r['nonfinite_flag'] and r['h5_sha256'] is None
    assert r['binding_sha256']==pair['binding'] and r['code_manifest_sha256']==pair['manifest']
    assert obs['sealed_permissions_restored'] and obs['arrays']==A['arrays'] and obs['bytes']==A['bytes']
    assert sum(v[2] for v in r[fields[10]])==77
    assert ('ACCEPT '+tag+' '+r['handoff_sha256']) in audit.decode().splitlines()
    v=canon(dict(schema='cl449-seal-v1',handoff_sha256=r['handoff_sha256'],entry_version=r['entry_version'],launch_id=tag,system=r['system'],sealed_utc=r['receipt_utc']))
    assert h(v)==obs['envelope_sha256']
    files[tag+'_envelope.json']=v
diff=[]
original=(Z.parent/'cl1229b_offline/supervisor.py').read_bytes()
for role in ['branch','code']:
    target=(Z/'package'/role/'cl449/supervisor.py').read_bytes()
    suffix=b'def _run('
    assert original.split(suffix,1)[1]==target.split(suffix,1)[1]
    diff.extend(difflib.unified_diff(original.decode().splitlines(True),target.decode().splitlines(True),'dispatch-C34/supervisor.py',role+'/cl449/supervisor.py'))
files['C34.diff']=''.join(diff).encode()
files['deployment.json']=canon(dict(cl='1229C',host='241',reviewer='Wayformer executor',role='synthetic',logs=ev,root_mode=priv,inventory=str(Z/'landing.json'),inventory_sha=h((Z/'landing.json').read_bytes()),new_files=land,dependencies=runtime,matched_after=57,matched_runtime=167,missing_after=0,conflicts=0,production_authorized=False))
for name,data in files.items():put(name,data)
