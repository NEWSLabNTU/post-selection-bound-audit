from c11 import *
import base64
ops=T/'cl1311_wf_table_ops'
run='WF-TABLE-CL1308-a01'
a=T/'cl1311_wf_table_parent_r4'/run
def obs(i):
 x=p(11).parents[1]/f'{i}_10.2.15.142'
 m=j(x/'meta.json')
 assert m['n']==i and m['rc']==0 and m['host']=='10.2.15.142'
 for k in ('stdout','stderr'): assert m[k+'_sha256']==h(x/(k+'.txt'))
 assert m['request_sha256']==hashlib.sha256(t(x/'request.txt').encode()).hexdigest()
 if i==3235:assert m['request_sha256']==h(ops/'preserve_157348.sh')
 return t(x/'stdout.txt').splitlines()
for f in ['POST_ACCEPT_SHELL_3235.json','HOLD_ACCEPTANCE_CONFLICT_CL1311.json','CLOSED_CL1311.json']:
 z=j(ops/f)
 for path,d in z['sha256_relative_to_T5'].items():assert h(T/path)==d,(path,d)
 print(f,len(z['sha256_relative_to_T5']),'bound files OK')
x=obs(3233)
w=json.loads(x[3])
assert w==j(a/'OUTER.json')==z['outer_script_json'] and w['complete_sha256']==h(a/'complete.json')
files={k:base64.b64decode(b,validate=True) for k,b in [v.split() for v in x[4:]]}
r=j(a/'complete.json')['receipts']
assert len(files)==len(x)-4==7 and set(files)==set(r)|{'complete.json'}
for k,data in files.items():
 assert data==(a/k).read_bytes()
 if k in r:assert r[k]==h(a/k)
c=j(a/'close.json')
assert c['sha256']==z['output_sha256'] and c['independent_match'] and len(c['sha256'])==6
assert w['pid']==j(a/'raw.json')['outer_pid']==157359 and j(a/'raw.json')['pid']==157363
assert w['rc']==j(a/'raw.json')['rc']==0 and z['submissions']==1
s,*cmds=map(json.loads,obs(3235))
assert s['before']==s['after']=='user:[4026531837]' and s['uid']==1000090
assert all(x['rc']==0 for x in cmds) and 'server=157347 session='+run+' id=$0 pane=%0 pane_pid=157348 dead=1' in cmds[2]['stdout']
assert '157348  157347 1000090 1000001 Zs Wed Dec 16 20:52:28 2026 bash' in cmds[3]['stdout']
assert s['first']==s['second']
raw=base64.b64decode(s['first']['base64'],validate=True)
assert raw==(ops/'157348_first.stat').read_bytes()==(ops/'157348_second.stat').read_bytes()
v=raw.split()
assert v[:4]==[b'157348',b'(bash)',b'Z',b'157347'] and len(v)==52 and v[21]==b'397942858'
assert int(v[51])==0 and s['first']['WIFEXITED'] and s['first']['WEXITSTATUS']==0
print('3233 raw 7/7. Six inventory hashes agree, private contents unexamined. Child, supervisor and original shell normal 0. No second acceptance.')
print(j(ops/'POST_ACCEPT_SHELL_3235.json')['chronology_taipei'])
