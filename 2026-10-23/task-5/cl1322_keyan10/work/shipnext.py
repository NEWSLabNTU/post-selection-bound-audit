from c22 import *
import zipfile
stem=sys.argv[1]
d=P/(stem+'.md')
receipt=P/('CLAIMS_'+stem+'.txt')
fullcheck(d)
for _,(x,hs) in claims(d).items():assert h(x)==hs
public=[d,receipt,B/'next22.txt',B/'abFinal22.txt',P/'b3/r2/AB.sha256',P/'b3/r3/AB_inputs22.py',P/'b3/r3/site22.py',P/'b3/open22.py']
public.extend([B/'rvnas22.txt',B/'batch_r2.txt'])
out=P/'HANDOFF_CL1322_20261218.zip'
with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED) as z:
 for f in public:
    assert not any(v in t(f) for v in ('BEGIN PRIVATE KEY','BEGIN OPENSSH','PRIVATE KEY-----','https://oauth'))
    z.write(f,f.relative_to(P).as_posix())
with zipfile.ZipFile(out) as z:
 assert len(z.namelist())==len(public) and z.testzip() is None
 for f in public:assert z.read(f.relative_to(P).as_posix())==f.read_bytes()
print(json.dumps([[f.name,f.stat().st_size,h(f),m] for f,m in zip([d,receipt,out],['text/markdown','text/plain','application/zip'])]))
