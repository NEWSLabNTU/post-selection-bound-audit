from pathlib import Path
from hashlib import sha256
import re
anchors={"pre09.py":"ebdeb5bd5566f648f90d48e184139b8379b8f7a87d21859c94b52a12d1ad9486","static09.py":"6a1968cd5d426e3b7f9668efced09d467c1037b931e9dd38931ab7bcd7c14247","static09.ps1":"8acbcdbcf4b320f66c3e4547f666f1f2a77ff8b5e5f32bfb3cd0a38e8d3f0e19","assemble09.py":"084d8af187a48e372f0911c2ffcb3a253c47e85e5420f489808e16b7809472a2","assemble09.ps1":"56b4bfa933eb34afb1032648ca7180949e1fad1b7319ca5772b72e7e06c4a495","annex_run09.py":"9413b341269da259f1beb60b1f1a45002a580f77d9b976d21ce0aa88271fcad3","attach_run09.ps1":"4d18ee8e31036dbc7fc4b0484c98add2fe056b257773f3aad77f330be0b44c16","receive09.ps1":"f25b59744505d224a729bb29b80abf3a2f3a135f912fe58f7bb0f16e897241a9"}
def h(b):return sha256(b).hexdigest()
D=Path(__file__).resolve().parent
N=D.parent/'q09'
F=D/'c'
A=Path.cwd()/'cl_mainline_coord_resume_20261226/takeover'
def pins(s,d):
    b=(A/('ND_RUN_30'+s+'.md')).read_bytes()
    assert h(b)==d
    return {x[0]:x[3] for x in (r.split(' | ') for r in b.decode('utf-8-sig').splitlines()) if len(x)==4 and x[1] in ('exec','sha')}
old='d725fdc2c815bbce48fa59b922e893ce4327c99b712d7c4a8e4e032ce9caf4c4'
new='60cfff6e2b0e427c6982e265e098ffbd7db9ffd8e386a00d8331ef4b72ead9d1'
a=pins('J',old)
b=pins('L',new)
m={old:new,'cc7be3e96be4906fce8bdc3b508c03e3fb43255b97c87ad016ac5d5db7fdb280':'1fd6b783369244667319fa90ebc51bdecd31a9f45673387f10ab380fb050f76a',
'a0d587f374af60a803c8d53ba547737ee771fb49722849a3232e6963e436cfb2':'b7736124bcee6fb063475eeed6bc9c623b141f47c6edf6c428cb66ba7cb17abc'}
for i in (8236,8235,8237,8238,8234,8564,8556,8557,8579,8580,8592,8593,8594,8595,8957):
    k='C'+str(i)
    m[a[k]]=b[k]
moves={"X.parent/'fixed/local08.json'":"F/'local10.json'",'candidate_30J':'c','records/build30j.txt':'records/build.txt','30j':'30l','30J':'30L','29Q09':'29Q10','AUDIT09':'AUDIT10','ND09_':'ND10_','bind09':'bind10','proposed09':'proposed10','1798608376':'1798610943','==89)':'==93)','expected 89':'expected 93','PUBLIC_REFS),9510':'PUBLIC_REFS),9811',"'09 desk":"'10 desk"}
for k,v in zip('nr9file n9man nn9 np9 ng9 ni9 nj9 nord9 ev9 is9 pu9 rev9 c9'.split(),'nr10file n10mf nn10 np10 ng10 ni10 nj10 nord10 ev10b n10co2 pu10 rev10 c10'.split()):
    moves[repr(k)]=repr(v)
out={}
for n,pin in anchors.items():
    data=(N/n).read_bytes()
    assert h(data)==pin
    s=data.decode('utf-8-sig')
    s=re.sub('[0-9a-f]{64}',lambda r:m.get(r[0],r[0]),s)
    for k,v in moves.items():s=s.replace(k,v)
    s=re.sub(r'09(?=\.(?:py|ps1|txt|json))','10',s)
    if n=='pre09.py':
        key="    need('P12_ND_29Q10_E30L' in proof[5])"
        assert s.count(key)==1
        s=s.replace(key,key+"""
    row,=[v.split(' | ') for v in proof if v.startswith('C9821 | ')]
    need((T/row[2][3:],row[3])==pins['C9155'] and pins['C9155'][0]==F/'issue_l.py')
    need(pins['C8160'][1]==p.bridge().ISSUE30 and pins['C8160'][0].name=='nd_issue_30i.py')""")
    if n=='static09.py':
        s=s.replace("F/'ordinary10.json',F/'manifest.txt',","F/'ordinary10.json',F/'manifest.txt',F/'side/worker_q3.py',F/'side/deploy_q2.py',")
    if n=='assemble09.py':
        s=s.replace("    if sys.argv[1]=='test':","""    get(F/'issue_l.py',pins['u10'])
    p.pair(get(X/'COST_30L.md',pins['n10co0']),get(X/'CLAIMS_COST_30L.txt',pins['n10coc']))
    if sys.argv[1]=='test':""")
    assert not any(x in s for x in ('29Q09','AUDIT09','30J','30j','09.py','09.ps1','09.json','09.txt','ND09_'))
    assert not any(k in s for k,v in m.items() if k!=v)
    dst=D/n.replace('09','10')
    assert not dst.exists()
    if n.endswith('.py'):compile(s,str(dst),'exec')
    out[dst]=s.encode('utf8')
    m[pin]=h(out[dst])
for f,raw in out.items():
    with f.open('xb') as stream:assert stream.write(raw)==len(raw)
    assert f.read_bytes()==raw
    print(f.name,h(raw))
