import csv,io,zipfile,difflib,hashlib,json,sys,ast,re
from pathlib import Path as P
Z=P(__file__).resolve().parent
Q=Z.parents[1]
T=Q.parents[2]
I=T/'cl1330_wf241_cuda_issuer'
log=(Z/'records/build.txt').open('x',encoding='utf8')
def eq(k,v,w):
    print(k,'observed',v,'expected',w,file=log,flush=True)
    if v!=w:raise ValueError(k)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p,h):
    data=p.read_bytes()
    eq(str(p),sha(data),h)
    return data
def save(n,b):
    with (Z/n).open('xb') as f:f.write(b)
    read(Z/n,sha(b))
    print(n,sha(b))
def rows(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig')),delimiter='\t'))
def enc(o):return (json.dumps(o,sort_keys=True,separators=(',',':'))+'\n').encode()
issued=rows(read(I/'ISSUED_CL1330.tsv','302d7cc582baf6870077938dc077ec60a84c2f2579f52478cc16ae1bd1e1b436'))
read(I/'SOURCE_CL1330.json','440f9b23a23c37f7f737ad01f1278a85007729f408a127794ba2c7ee2d3b697a')
data=read(Z/'WF241_B_REVIEW.zip','c601fb9c5dcf85c6235d70315e2e77e0591afdefa5a7a67711d08792311d361a')
arc=zipfile.ZipFile(io.BytesIO(data))
def draft(n):return arc.read('draft/'+n+'.review')
plain={}
for row in issued:
    n=row['file']
    raw=read(I/n,row['sha256'])
    eq(n+' bytes',len(raw),int(row['bytes']))
    plain[('review/' if n in ('outer.py','arguments.tsv') else '')+n]=raw
eq('issued',len(plain),17)
for n in ['plan.md','launch241.py','code/launch/blindfit_launch.sh']:plain[n]=draft(n)
for n in ['RECHECK.tsv','desktop.py','verify_binding.py','caller241.py']:plain['review/'+n]=draft(n)
plain['review/unbound.py']=draft('code/cl449/realbind.py')
plain['review/outer.template.py']=draft('outer.py')
plain['review/CODE43.projected.sha256']=arc.read('review/CODE43.projected.sha256')
plain['review/entry.py']=read(Z/'entry_r2.py','05ca658abaf111871e068fe0c15ed366bebc6269fdd7da8e06bf54ebb2397377')
stage=read(Z/'stage.py','948fed276dfb3f6b5d54b59a87eb5432b20fff9b046559a24993fe84df85d13e')
sign=json.loads(plain['sign.json'])
eq('sign',sha(plain['sign.json']),'d886291767acb8dfab5607760c1fa7c839af95fb01a9bd9d8a375b8e26233c09')
m=read(T/'cl829_mtr_formal_training_entry/exec/cl1330_mt/review7/code/site241.py','1d74240d006885421c63a8706a67ed104b276bd8c33fcefd2a8ef4ed82ccda4e')
for key in ('available30','credit30'):
    def fn(raw):
        text=raw.decode().replace('\r','')
        return ast.get_source_segment(text,next(n for n in ast.parse(text).body if getattr(n,'name',None)==key))
    for blob in (plain['review/entry.py'],(Z/'room.sh').read_bytes().split(b"'WFROOM'\n")[1].split(b'\nWFROOM')[0]):
        eq(key,sha(fn(blob).encode()),sha(fn(m).encode()))
old={}
final={k:sha(v) for k,v in plain.items()}
rc=rows(draft('RECHECK.tsv'))
for row in rc:
    n=row['member']
    if n in ('cl449/realbind.py','launch/blindfit_launch.sh'):continue
    old[n]=row['actual_old_sha']
    final['code/'+n]=sha(draft('code/'+n))
    if n!='cl449/supervisor.py':eq(n,final['code/'+n],old[n])
eq('old',len(old),41)
a=read(Q/'cl1229b_offline/supervisor.py',old['cl449/supervisor.py']).splitlines(True)
b=draft('code/cl449/supervisor.py').splitlines(True)
patch=[];changed=b'';rebuilt=b''
for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
    if op=='equal':
        patch.append([i,j,0])
        rebuilt+=b''.join(a[i:j])
    elif k<l:
        diff=b''.join(b[k:l])
        patch.append([0,0,len(diff)])
        changed+=diff
        rebuilt+=diff
eq('patch',sha(rebuilt),sha(b''.join(b)))
save('SUPERVISOR.diff',b''.join(difflib.diff_bytes(difflib.unified_diff,a,b,b'old',b'B')))
code={k[5:]:h for k,h in final.items() if k.startswith('code/')}
eq('members',len(code),43)
manifest=''.join('%s  %s\n'%(code[r['member']],r['member']) for r in rc).encode()
eq('manifest',sha(manifest),'d4dc455304b1cee1d2282a4a158cb70deb23a6d0b7e693c9423965311dbb9c87')
eq('copy',sha(plain['review/CODE43.projected.sha256']),sha(manifest))
for k,d in sign['systems'].items():
    binding=plain[k+'.json']
    eq(k,sha(binding),d['binding'])
    eq('code',json.loads(binding)['code']==code,True)
    for key in ('release','unlock'):eq(k+key,sha(plain['authority/'+k+'.'+key+'.json']),d[key])
    eq(k+' plan',sha(plain['plan.md']),d['plan'])
eq('decision',sha(plain['review/decision.txt']),'a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22')
eq('outer',sha(plain['review/outer.py']),'008644c6e44d64240e0ab0c9ce092ba955a3b448bcc70d124474f3d5f819fdcb')
eq('args',sha(plain['review/arguments.tsv']),'d5f6d5d0b9112e973b9dbb9231b31c2075b8ea81da07cf387e9360bcbc2c028b')
header=enc(dict(old=old,patch=patch,plain=[[n,len(v)] for n,v in plain.items()],final=final))
packet=header+changed+b''.join(plain.values())
script=b"set -eu\numask 077\n"+sign['python'][0].encode()+b" -IBS -c '"+stage.replace(b"'",b"'\"'\"'")+b"' "+sha(packet).encode()+b" <<'WF_PLAIN_DEPLOY'\n"+packet+b"WF_PLAIN_DEPLOY\n"
eq('LF',packet.endswith(b'\n'),True)
eq('delim',script.count(b'WF_PLAIN_DEPLOY'),2)
eq('plain',script.decode('utf8').encode()==script,True)
save('INSTALL.json',header)
save('place.sh',script)
print('RESULT: PASS',file=log)
