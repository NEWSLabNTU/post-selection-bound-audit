"""CL1271.P1. Validate issued bytes and build one ordinary plaintext request. No SSH here."""
import csv,datetime as dt,hashlib,io,json,re
from pathlib import Path as P
Z=P(__file__).resolve().parent
T=Z.parents[3]
D=T/'cl1271_wayformer_b_issuance'
base='/home/thsxw/cl788/wf1206'
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok,k):
    if not ok:raise ValueError(k)
def read(p,h):
    need(p.resolve(strict=True)==p and p.is_file() and p.is_relative_to(T),p)
    raw=p.read_bytes()
    need(sha(raw)==h,p)
    return raw
def save(n,b):
    p=Z/n
    with p.open('xb') as f:f.write(b)
    print(n,len(b),sha(read(p,sha(b))))
def table(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig')),delimiter='\t'))
dispatch=read(D/'DISPATCH_CL1271_241_B_NINE_r2.md','ac6ab547fb5402b77f49aa57b079eeaf7f09d9a6451f93079279437e987c4cb3')
receipt=read(D/'CLAIMS_DISPATCH_CL1271_241_B_NINE_r2.txt','5872569cb739046ea1b5494dfa277236a1a0922af8150c7e53ec83ff892b06f1')
def passed(r,b):return r.splitlines()[1].decode()=='draft sha256 after fill: '+sha(b) and r.strip().endswith(b'RESULT: PASS')
need(passed(receipt,dispatch),'dispatch gate')
pins={int(i):(T/path,h) for i,path,h in re.findall(r'^C(\d+) \| (?:sha|exec) \| T5\\(.+) \| ([a-f0-9]{64})\s*$',dispatch.decode(),re.M) if int(i)<=34}
need(len(pins)==34,'dispatch list')
data={i:read(*pins[i]) for i in range(1,35)}
def digest(i):return pins[i][1]
need(passed(data[30],data[5]) and passed(data[31],data[6]),'review receipts')
source=json.loads(data[2])
decision=data[1].decode()
need(source['decision_path']==str(pins[1][0]) and source['decision_sha256']==digest(1),'decision link')
need(source['thread_id']=='01a27474-120c-7171-8551-6a17736d87c1' and source['user_message_id']=='01a27850-5274-7de0-ac15-b1421211c0ea','coordination source')
ms=int(source['user_message_id'].replace('-','')[:12],16)
date=(dt.datetime(1970,1,1,tzinfo=dt.timezone.utc)+dt.timedelta(milliseconds=ms)).astimezone(dt.timezone(dt.timedelta(hours=8))).isoformat(timespec='milliseconds')
need(date==source['signed_at'] and source['owner']=='负责人','source role and time')
scope='CL1206_DEV_BLIND_FIT_ONLY'
need(source['scope']==scope and scope in decision and source['launch_authorized'] is False,'scope')
need('已存在则不覆盖、停报' in decision and '任何一颗的启动令' in decision and all(base+'/'+n in decision.splitlines()[5] for n in ['authority','runs']),'placement only')
need(source['signed_documents']==[dict(path=str(pins[i][0]),sha256=digest(i)) for i in range(3,7)],'attachments')
sheet=data[3].decode()
need(all(digest(i) in sheet for i in (4,17,18,19,20,22,23,24,27,28,29)),'sheet')
proposal=table(data[4]);issued=table(data[7])
need(len(proposal)==len(issued)==9,'issued set')
sign=json.loads(data[17])
need(sign['launcher']==digest(23) and sign['shell']==digest(24),'launch pins')
manifest={line[66:]:line[:64] for line in data[22].decode().splitlines()}
need(len(manifest)==43 and manifest['launch/blindfit_launch.sh']==digest(24),'manifest')
files=[];raw=[];proof=[]
for j,seed in enumerate((20261006,20261007,20261008)):
    attempt='wf%d_a01'%seed
    need(decision.count(attempt)==1 and '- '+attempt+'：同意签发 B。' in decision.splitlines(),'decision '+attempt)
    d=sign['systems'][str(seed)];b=json.loads(data[18+j])
    need(d['manifest']==digest(22) and d['plan']==digest(29) and d['binding']==digest(18+j),'seed pins')
    need(b['system']==seed and b['code']==manifest and b['run_root']==base+'/runs/'+str(seed) and b['runtime']['device']=='cpu','configuration')
    lab=b['labels']
    for k,kind in enumerate(('unlock','release','owner')):
        pos=3*j+k;i=8+pos
        line=issued[pos];pr=proposal[pos]
        name=str(seed)+'.'+kind+'.json';dest=base+'/authority/'+name
        need(line['file']==name and line['target']==dest and pins[i][0]==D/'authority'/name and dest in sheet,name)
        need(line['sha256']==digest(i) and int(line['bytes'])==len(data[i]),name)
        need((pr['attempt'],pr['seed'],pr['kind'],pr['target_241'],pr['scope'])==(attempt,str(seed),kind,dest,scope),name)
        need(pr['binding_sha256']==d['binding'] and pr['unsigned_table_sha256']==digest(17) and pr['manifest_sha256']==digest(22) and pr['plan_sha256']==digest(29) and pr['draft_sha256']==d['draft'] and pr['release_pin']==d['release'] and pr['unlock_pin']==d['unlock'],name)
        x=json.loads(data[i])
        if kind!='owner':
            need(d[kind]==pr['proposed_sha256']==digest(i) and lab[kind+'_path']==dest,name)
        if kind=='unlock':
            need(lab['unlock_sha256']==digest(i) and x['seed']==seed and x['draft'] is False and x['purpose']=='scoring' and x['registration_sha256']==digest(29) and x['registration_path']==base+'/plan.md' and x['phrase']=='DEV-UNBLIND:scoring:'+digest(29),name)
        elif kind=='release':
            need(x['schema']=='cl449-release-v1' and x['system']==seed and x['binding_sha256']==d['binding'] and x['code_manifest_sha256']==digest(22) and x['phrase']=='RELEASE-CL449-BLIND-FIT:%d:%s'%(seed,d['binding']),name)
        else:
            need(pr['proposed_sha256']=='UNSET' and all(x[a]==source[a] for a in ('owner','signed_at','scope','decision_path','decision_sha256')),name)
            need(x['attempt']==attempt and x['seed']==seed and x['sign_sha256']==digest(17) and x['binding']==d['binding'] and x['release']==d['release'],name)
        need(data[i].isascii() and b"'" not in data[i] and data[i].count(b'\n')==1 and data[i].endswith(b'\n'),name)
        files.append((name,len(data[i]),digest(i)))
        raw.append(data[i])
        proof.append(dict(claim=i,source=str(pins[i][0]),target=dest,sha256=digest(i),bytes=len(data[i]),row=pr['C02_row'],attempt=attempt,role=kind))
dep=[]
for i in [17,18,19,20,29,23,24]:
    n='code/launch/blindfit_launch.sh' if i==24 else pins[i][0].name
    dep.append((n,len(data[i]),digest(i)))
    proof.append(dict(claim=i,source=str(pins[i][0]),target=base+'/'+n,sha256=digest(i),bytes=len(data[i]),role='dependency'))
rootlog=read(Z.parent/'cl1258_place/route_hex.txt','cb6c5a94284dad9d7406d41fa4171b1e71ae2c9f3d97508f8a415c867b56a64f')
old=json.loads(rootlog.splitlines()[2])
need(old['path']==base and old['mode']=='0700' and old['identity']==[2065,43653008],'root link')
req=(Z/'receiver.py').read_bytes().replace(b'__DEPENDENCIES__',json.dumps(dep).encode('ascii')).replace(b'__TARGETS__',json.dumps(files).encode('ascii'))
need(b"'" not in req and req.isascii(),'plaintext receiver')
# Copy the issued file bytes literally into a quoted printf argument. No JSON serialization of payloads.
request=b"set -eu -o pipefail\numask 077\nbuiltin printf '%s' '"+b''.join(raw)+b"' | /usr/bin/python3 -IBSu -c '"+req+b"'\n"
save('PC_EVIDENCE.json',json.dumps(dict(source=digest(2),decision=digest(1),thread=source['thread_id'],message=source['user_message_id'],time=date,scope=scope,launch=False,attachments=source['signed_documents'],files=proof,prior_root=old),indent=2).encode())
save('placement.sh',request)
