from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'PREP_CARDS_AND_NONLABEL_ID_20261227.md','7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2','c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22')
import re,json
pins={k:(T/path[3:],h) for k,_,path,h in (s.split(' | ') for s in doc if ' | sha | ' in s)}
def checked(k):
    path,h=pins[k]
    ck('present '+k,path.is_file(),True)
    data=path.read_bytes()
    ck(k+' identity',hashlib.sha256(data).hexdigest(),h)
    return data.decode('utf-8-sig').splitlines()

ck('all administrative bindings',len(pins),19)
rows={k:checked(k) for k in pins}
for k,j in [('C1936','C1937'),('C1996','C1997'),('C2003','C2004')]:
    ck(j+' body',rows[j][1],'draft sha256 after fill: '+pins[k][1])
    ck(j+' end',rows[j][-1],'RESULT: PASS')
for k in ('C2002','C2008'):
    x=json.loads('\n'.join(rows[k]))
    print(k,'schema',list(x.keys()) if isinstance(x,dict) else type(x).__name__)
    if k=='C2002':
        t=json.dumps(x,ensure_ascii=False)
        for phrase in ('01a2b7ee-d8da-7fc0-bdd6-6243cd6a45dc','同意，代转这次只读清点','同意，限上述字节核对并代转'):
            print(k,'owner marker',phrase,'observed',phrase in t,'expected direct or recorded text')
        for i,line in enumerate(rows[k],1):
            if any(a in line for a in ('243','同意','字节','清点','01a2b7ee')):print(k,i,line[:1600])
    else:
        for i,line in enumerate(rows[k],1):
            if any(a in line for a in ('243','科研（11）','01a279ce')):print(k,i,line[:480])
for k in ('C1925','C1816','C1930','C1996','C2003','C2010'):
    for i,s in enumerate(rows[k],1):
        if s.startswith(chr(96)*3+'claims'):break
        if not s.strip() or ' | sha | ' in s: continue
        if k=='C1925' and not (i<=14 or 'host' in s): continue
        if k in ('C2003','C2010') and not re.search(r'243|科研（11）|01a279ce',s): continue
        if k=='C1816' and not re.search('停|不得|不再',s): continue
        if k in ('C1930','C1996') and not re.search('核|清单|程|原|停|后续',s): continue
        if '受限' in s or 'Dense' in s:continue
        print(k,i,re.sub(r'\b[a-f0-9]{64}\b','<bound>',s[:1000]))
print('No dereference from catalogue, no host calls. Other roles digest only.')
