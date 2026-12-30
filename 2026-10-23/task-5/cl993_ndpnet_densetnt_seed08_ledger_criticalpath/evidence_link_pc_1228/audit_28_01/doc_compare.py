from pathlib import Path
import hashlib,json,re,sys,ast
work=Path(__file__).resolve().parent
prev=work.parent
T=Path.cwd()
def sha(b):
    return hashlib.sha256(b).hexdigest()
def ck(label,actual,expected):
    print(label,'observed=',actual,'expected=',expected,flush=True)
    if actual!=expected:
        raise SystemExit(2)
def pinned(p,expected):
    b=p.read_bytes()
    ck(p.name,sha(b),expected)
    return b
import stat,os
def stamp(s):
    return (s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns,s.st_nlink)
note=pinned(work/'REQUEST_ADMIN28.txt','4eab36211ec56800d9e50b68ae46229caa836c50c6542a0aca3c61fc0b06846c').decode().splitlines()
f=Path(sys.argv[1])/'ACK28_once.sh'
ck('locator equals original',f==T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/event30/records/PC28_build_links/ACK28_once.sh',True)
ck('request key',note[4].split()[-1],f.name)
ck('original preparation status only',note[5].split()[-1],'NONE')
ck('line 8 syntax',bool(re.fullmatch(r'Prepared SHA256 +[0-9a-f]{64}',note[7])),True)
claim=note[7].split()[-1]
a=f.lstat()
ck('one regular file',stat.S_ISREG(a.st_mode) and a.st_nlink==1 and not (getattr(a,'st_file_attributes',0)&1024),True)
ck('no redirected path',f.resolve(strict=True)==f,True)
ck('byte length from line 7',a.st_size,int(note[6].split()[-1]))
with f.open('rb') as fd:
    ck('same object',stamp(os.fstat(fd.fileno()))==stamp(a),True)
    digest=hashlib.file_digest(fd,'sha256').hexdigest() if hasattr(hashlib,'file_digest') else sha(fd.read())
ck('same identity after hash',stamp(a)==stamp(f.lstat()),True)
ck('original raw request vs line 8',digest,claim)
status=pinned(work/'records/custody.tsv','8ad614cce4664a202dbeaebb30e17f056fd5dfa930dfa9a751ac53ad2c5e0eaf').decode().splitlines()
ck('admin availability, original evidence only',[row.split()[:4] for row in status[1:]],[[s,'MATCH','START_BOUND','MATCH'] for s in ['20261006','20261007','20261008']])
old=pinned(work/'CLAIMS_DENSE_LINKS_1228.txt','804453c3ad8b724b4e6533db3fb00b4017ccb670b629a819ae90b4c628bed733').decode('utf-8-sig').splitlines()
ck('history',[int(m.group(1)) for l in old if (m:=re.match(r'line (\d+): ',l))],[12,13,14,24,48,49,50,51,52,53,54,55])
ck('original refusal retained',old[-1],'RESULT: REFUSE')
print('Original candidate present. No creation, render, register, authentication probe or station action.')
