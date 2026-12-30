from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
T=D.parents[15]
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(k)
def h(b):return sha256(b).hexdigest()
def read(p,pin):
    raw=p.read_bytes()
    eq(p.name,h(raw),pin)
    return raw
def pair(p,q):
    text=q.read_text(encoding='utf-8-sig').splitlines()
    eq(q.name,text[-1],'RESULT: PASS')
    eq('filled',text[1],'draft sha256 after fill: '+h(p.read_bytes()))
def ref(p,i):
    r,=[l for l in p.read_text(encoding='utf-8-sig').splitlines() if l.startswith('C%d | sha | '%i)]
    _,_,name,pin=r.split(' | ')
    x=T/name[3:]
    read(x,pin)
    print(r)
    return x
import datetime,types,sys,io,contextlib,json
A=T/'cl_mainline_coord_resume_20261226/takeover'
name='P12_SIDE_AND_P09_LINK_29Q5'
order=A/(name+'.md')
ack=A/('CLAIMS_'+name+'.txt')
read(ack,'367f6e037a84d9c840b3f7fc3669f03ac1e791f1a45a61ee51744abfd8ecf727')
read(order,'d4b199c562217ef1bc6b746a920f2a5afad3018560e81b9be93b96baaa6b1fcd')
pair(order,ack)
refs={i:ref(order,i) for i in (7012,7013,7014,7712,7713,7714,7715,7716,7717,7660,7661)}
for i in (7712,7660):pair(refs[i],refs[i+1])
read(D/'PLAN5.txt','a6c7379a7554e93b4a50dccc34ba1891655713c6dbe0523b2cba0819a50ca3fa')
entry=D/'dispatch5.ps1'
ps=read(entry,'9de64724d982fe38e00fbd4648dd7cf91e5a9a043e2aea14dddda28bd6898b8d')
read(D/'stage5.ps1','f8e498276570091aa8c6868435c431be14bc16e43e77aaed57b795443fae47e6')
table=read(D/'ACCESS5.txt','81c14fe8415d0b95a378deb75684ef1986c856d2a0b261a4dedf11661a363eef').decode()
binder=D/'side_bind.py'
src=read(binder,'6a8c70e276bfe18ead2a28b1540955f3807f52100875f0de626003c8ff4b42ba')
B=types.ModuleType('offline')
B.__file__=str(binder)
exec(compile(src,B.__file__,'exec'),vars(B))
eq('T5',B.T,T)
holder=D.parents[8]/'preflight/hold.ps1'
read(holder,'86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce')
for k in [h(src),B.REQUEST,"'NDPNet','side3','ND29Q5-SW01','ND29Q5-local',1",'$i -lt 9;','Invoke-NdSide3','--script $requestQ --timeout 180']:
    eq('entry binding '+k,ps.count(k.encode()),1)
def rel(p):return 'T5'+chr(92)+str(p.relative_to(T))
runs={x.split(' | ')[-1] for x in table.splitlines() if x.startswith('RUN | pc | ')}
eq('access',runs=={rel(p) for p in (entry,holder,binder)},True)
eq('sole new write',[x for x in table.splitlines() if x.startswith('WRITE')],['WRITE | 241 | /home/thsxw/P12_ND_29O01/side_q4'])
raw=read(refs[7714],B.REQUEST)
valid=B.parse(read(refs[7715],B.REPLY))
eq('original request',len(raw),25781)
lo,hi=[int(datetime.datetime.fromisoformat(x+'+08:00').timestamp()) for x in ('2026-12-29T23:10:00','2026-12-30T00:10:00')]
row='NDP_INSTALL_ONCE | ND29Q5-SW01 | ND29Q5-local | 1 | 241 | 180 | 1798557000 | 1798560600 | [C7714] | [C8102]'
eq('Taipei window',row.split(' | ')[6:8],[str(lo),str(hi)])
l1='C7714 | sha | '+rel(refs[7714])+' | '+B.REQUEST
l2='C8102 | exec | '+rel(entry)+' | '+h(ps)
f=chr(96)*3
order5='\n'.join(['SYNTHETIC FORMAT TEST ONLY','Action: run',row,table,f+'claims',l1,l2,f])
home=D/'records/fixture5'
home.mkdir()
B.A=home
log=home/'ssh_log'
log.mkdir()
request=home/'side_only.sh'
def put(p,b):
    with p.open('xb') as g:g.write(b)
put(request,raw)
def fixture(k,text):
    md=text.encode()
    receipt=('commit_gate v6 on OFFLINE FORMAT ONLY\ndraft sha256 after fill: '+h(md)+'\nRESULT: PASS\n').encode()
    put(home/(k+'.md'),md)
    put(home/('CLAIMS_'+k+'.txt'),receipt)
    return k+'.md',h(md),h(receipt),str(request)
def invoke(op,fields,code):
    old=sys.stdin
    sys.stdin=io.StringIO(json.dumps([op,*fields,code]))
    result=io.StringIO()
    try:
        with contextlib.redirect_stdout(result):B.main()
    finally:sys.stdin=old
    return result.getvalue().strip()
def reject(k,fn):
    try:fn()
    except ValueError:value=True
    else:value=False
    eq(k,value,True)
params=fixture('valid',order5)
eq('before full',invoke('before',params,None),str(hi))
for k,bad in [('slot',row.replace(' | 1 |',' | 2 |')),('old',row.replace('ND29Q5-SW01','ND29Q3-SW01')),
              ('missing',''),('duplicate',row+'\n'+row)]:
    p=fixture(k,order5.replace(row,bad))
    reject(k,lambda:invoke('before',p,None))
for i,line in enumerate([l1,l2]):
    for k,bad in [('repeat',line+'\n'+line),('pin',line[:-64]+'0'*64)]:
        p=fixture(k+str(i),order5.replace(line,bad))
        reject(k+str(i),lambda:invoke('before',p,None))
reject('right endpoint',lambda:B.terms(row.split(' | '),hi,{},{}))
call=log/'0001_10.4.42.241'
call.mkdir()
def enc(x):return json.dumps(x).encode()+b'\n'
out=dict(state='SIDE_READ_BACK',files=valid,bytes=28869,time_ns=1)
def parts(reply=out,rc=0,err=b''):
    stdout=enc(reply)
    meta=enc(dict(n=1,host=B.HOST,request_sha256=h(raw),start='fixture',end='fixture',rc=rc,
                  stdout_sha256=h(stdout),stderr_sha256=h(err)))
    return {'request.txt':raw.replace(b'\n',b'\r\n'),'stdout.txt':stdout,'stderr.txt':err,'meta.json':meta,'index.jsonl':meta}
ok=parts()
for n,b in ok.items():put((log if n=='index.jsonl' else call)/n,b)
eq('after full',invoke('after',params,0),'SIDE_READ_BACK')
for key,x in [('state','SUPPORT_READ_BACK'),('bytes',28868),('time_ns',0),('files',dict(valid,**{'worker_q3.py':'0'*64}))]:
    reject(key,lambda:B.post(raw,parts(dict(out,**{key:x})),valid,0))
for key,p in [('inner',parts(rc=1)),('stderr',parts(err=b'x')),('index',dict(ok,**{'index.jsonl':b'{}\n'}))]:
    reject(key,lambda:B.post(raw,p,valid,0))
reject('outer',lambda:B.post(raw,ok,valid,1))
print('RESULT: PASS')
