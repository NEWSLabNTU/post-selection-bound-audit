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
doc=pair(A/'PREP_WOMD_FIRST_ID_241_20261227.md','1ef4ca4fc18c7b98cefce59a918c163a22f4e6d7f1f1d1b19784e600cb867106','bf77a18b00d9e2b874d374cd5c6ea2eb18bbd4aa458b5cc41f7c41ff9886ed12')
import re
pins={k:(T/path[3:],h) for k,_,path,h in (s.split(' | ') for s in doc if ' | sha | ' in s)}
def checked_bytes(k):
    path,h=pins[k]
    ck('present '+k+' '+str(path.relative_to(T)),path.is_file(),True)
    b=path.read_bytes()
    ck(k+' sha',hashlib.sha256(b).hexdigest(),h)
    return b

prev=checked_bytes("C1808").decode("utf-8-sig").splitlines()
for s in prev:
    if s.startswith(('C07 | sha | ','C09 | sha | ')):
        k,_,p,h=s.split(' | ')
        pins[k]=(T/p[3:],h)
def admin(k,filename):
    ck(k+' local reference',pins[k][0],T/'cl1329_keyan11/b2_1226'/filename)
    return checked_bytes(k).decode('utf-8-sig').splitlines()

# Previous PC administrative receipts only, STEP1 L24,28,30,31,33. No dereferencing.
for k,f,ranges in [('C07','look_i5_02_call01.txt',[(18,30),(35,38)]),
                   ('C09','look_i5_01_call01.txt',[(2,4),(82,84),(112,144),(188,213)])]:
    rows=admin(k,f)
    for start,stop in ranges:
        for i in range(start,stop+1):
            line=rows[i-1]
            if re.search(r'dense|mtr|trace.cuts',line,re.I):continue
            # Emit only historic path, receipt, field and digest tokens, never the contents of a referenced file.
            paths=re.findall(r'(?:/home/thsxw/|/mnt/|/usr/|/opt/|[.\w-]+/)[\w.=/+-]+|[\w.-]+\.(?:py|json|sha256|lock|sh)\b',line)
            tags=re.findall(r'(?<![A-Za-z0-9_])[A-Za-z][A-Za-z0-9_.-]{1,60}(?![A-Za-z0-9_])',line)
            tags=[t for t in tags if re.search('program|source|code|software|root|entry|version|hash|sha|python|numpy|binding|tree|launch|manifest|pin|config|env|deploy|session|runtime|ledger|interpreter|plan|reference|exec',t,re.I)]
            hashes=re.findall(r'\b[a-f0-9]{64}\b',line)
            if paths or tags or hashes: print(k,i,'paths',paths[:8],'tags',tags[:12],'pins',hashes[:8])
print('source locators only')
