"""PC static materialization and preparation for CL1258. No remote invocation."""
import base64,csv,datetime as dt,hashlib,io,json,re,shlex,stat,zlib
from pathlib import Path as P
Z=P(__file__).resolve().parent
Q=Z.parent
T=Q.parents[2]
D=T/'cl1258_wf_b_241_place49'
R=Q/'cl1251_review'
F=Q/'fit241'
base='/home/thsxw/cl788/wf1206/'
def need(ok,what):
    if not ok:raise ValueError(what)
def sha(x):return hashlib.sha256(x).hexdigest()
def now():return dt.datetime.now(dt.timezone(dt.timedelta(hours=8))).isoformat()
def read(p,pin):
    need(p.resolve(strict=True)==p and stat.S_ISREG(p.lstat().st_mode),str(p))
    data=p.read_bytes()
    need(sha(data)==pin,str(p))
    return data
def save(name,data):
    p=Z/name
    with p.open('xb') as w:need(w.write(data)==len(data),name)
    read(p,sha(data))
    print(name,len(data),sha(data))
def main():
    f=read(D/'DISPATCH_CL1258_WF_B_241_PLACE49_r2.md','f52cfae49f605485b2ce964873363716e577fc75905efa51120e54ca090144d4')
    c=read(D/'CLAIMS_DISPATCH_CL1258_WF_B_241_PLACE49_r2.txt','f3bafdf0b4cc5f8feed7a0aea0cdc74b90123755835e1546841aab6ee0dd88ca')
    need(c.strip().endswith(b'RESULT: PASS') and sha(f).encode() in c.splitlines()[1],'receipt')
    pins={int(n):(T/p,h) for n,p,h in re.findall(r'^C(\d+) \| (?:sha|exec) \| T5\\(.+) \| ([0-9a-f]{64})\s*$',f.decode(),re.M)}
    def raw(i):return read(*pins[i])
    def table(i):return list(csv.DictReader(io.StringIO(raw(i).decode()),delimiter='\t'))
    need(sha(raw(1))=='94d4b3a39a25aba1bb136bad57dbf1ff20f39f62ae7e1131c2f5990d34e0203b','owner')
    raw(43)
    inv=table(17)
    m=table(8)
    need(len(m)==43 and len(inv)==49,'size')
    need(b''.join((r['proposed']+'  '+r['relative']+'\n').encode() for r in m)==raw(30),'manifest')
    ch=json.loads(raw(14))['evidence']
    need(ch['proposed_manifest']==sha(raw(30)) and ch['decision']=='UNISSUED','chain')
    expected={'plan.md':pins[2],'launch241.py':pins[37]}
    tmp={}
    for k,j,i in [('sign',13,38),('20261006',10,39),('20261007',11,40),('20261008',12,41)]:
        a=ch['projections'][k]
        wr=json.loads(raw(j))['evidence']
        need(a==wr['identity'] and a['before']==pins[i][1] and a['source']==str(pins[i][0]),k)
        data=bytearray(raw(i))
        need(len(a['byte_spans'])==(10 if k=='sign' else 1),k)
        for edit in a['byte_spans']:
            x=edit['offset']
            need(edit['length']==64 and data[x:x+64]==edit['old'].encode(),k)
            data[x:x+64]=edit['proposed'].encode()
        need(sha(data)==a['projected'],k)
        name=k+'.json'
        tmp[name]=bytes(data)
        expected[name]=(Z/name,a['projected'])
    for i,r in enumerate(m,1):
        n='code/'+r['relative']
        p=F/n if i!=5 else pins[29][0]
        need(r['ordinal']==str(i) and r['target']==base+n and r['review_source']==str(p) and n not in expected,n)
        expected[n]=p,r['proposed']
    need(len(expected)==49 and {r['target'] for r in inv}=={base+n for n in expected},'names')
    rows=[];payload=[]
    for r in inv:
        target=r['target'];n=target[len(base):];p,h=expected[n]
        need(r['role']=='project' and r['proposed_pin']==h and re.fullmatch('[0-9a-f]{64}',h),target)
        origin=r['source_proposed']
        if n in tmp:
            need(origin=='projection: '+p.stem+'.review.json',n)
            origin=str(R/(p.stem+'.review.json'))
            b=tmp[n]
        else:
            need(origin==str(p) and Q in p.parents,n)
            b=read(p,h)
        rows.append(dict(row=r['row'],target=target,source=str(p),origin=origin,planned=h,source_sha=sha(b),size=len(b),verified=now()))
        payload.append([n,h,base64.b64encode(b).decode()])
    for name,data in tmp.items():save(name,data)
    for r in rows:read(P(r['source']),r['planned'])
    save('sources.json',json.dumps(rows,indent=1).encode())
    data=json.dumps(payload,separators=(',',':')).encode()
    body=(Z/'receiver.py').read_text(encoding='ascii').replace('PIN_FOR_STREAM',sha(data))
    stream=base64.b64encode(zlib.compress(data,9)).decode()
    # Shell builtin feeds a pipe. Neither a here-document nor any temporary server file.
    req="set -eu -o pipefail\numask 077\nbuiltin printf '%s' '"+stream+"' | /usr/bin/python3 -IBSu -c "+shlex.quote(body)+"\n"
    save('place49.sh',req.encode('ascii'))
    print('source and target verification complete',len(rows),sum(r['size'] for r in rows),sha(data))
if __name__=='__main__':main()
