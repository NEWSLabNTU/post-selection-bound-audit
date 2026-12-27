"""CL1247 coordinator read-only PC package check. Never write to the release or run shell payloads."""
from pathlib import Path as P
import hashlib, json, sys, csv, io, tarfile, re
T=P(__file__).resolve().parent.parent
D=T/'cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020'
R=D/'release_cl1204'
F=R/'final'
def h(b): return hashlib.sha256(b).hexdigest()
def checked(p,dig):
    b=p.read_bytes()
    assert h(b)==dig, (str(p),h(b),dig)
    return b
def obj(p):return json.loads(p.read_bytes())
supp=T/'cl1204_wf_womd_s08_p6_p7_supplement'
parent=checked(supp/'SUPPLEMENT_CL1204_WF_WOMD_S08_AFTER_P6_r3.md','6ee2f8cbedefbd99b5f84b8d5cb30d6179574a1328069813d1bc4b716354bcb5')
for line in parent.decode('utf8').splitlines():
    a=line.split(' | ')
    if a[0] in 'C11 C12 C13 C14 C16 C17 C21 C22 C23 C32 C34'.split():
        checked(T/a[2][3:],a[3]);print('authority',a[0],a[3])
for f,dig in obj(R/'inputs.json').items(): checked(T/f,dig)
delivery=checked(R/'DELIVERY_CL1204_S08_P6_P7.md','fbd0636afa9096f59437e4e298530bd7816acf6ea1a47c739cafdf73f3aa9019')
for line in delivery.decode('utf8').splitlines():
    a=line.split(' | ')
    if len(a)==4 and a[1] in ('sha','exec') and a[2].startswith('T5\\'):
        checked(T/a[2][3:],a[3]);print('delivery',a[0],a[3])
index=checked(F/'SHA256SUMS.txt','578b02a7b1a2d52246c5ef7497401b81b8ea131cddaee1ca3234fe850f7dd10f')
listing={}
for l in index.decode().splitlines():
    dig,path=l.split('  ',1)
    p=P(path);k=p.relative_to(F).as_posix()
    assert k not in listing
    listing[k]=checked(p,dig)
assert len(listing)==20
assert {p.relative_to(F).as_posix() for p in F.rglob('*') if p.is_file()}==set(listing)|{'SHA256SUMS.txt'}
M=D/'p6_s08/MANIFEST.json'
files=obj(M)['files']
receipt=obj(M.with_name('LANDING_RECEIPT.json'))
terminal=json.loads((D/'records/wait_p6_s08/terminal.txt').read_bytes().split(b' ',1)[1])
assert (terminal['epoch'],terminal['step'])==(150,570150)
assert files[0]['sha256']==terminal['sha256'] and files[0]['source']==terminal['checkpoint']
assert (receipt['manifest_sha256'],receipt['label'],receipt['status'])==(h(M.read_bytes()),'s08','pass')
assert len(files)==len(receipt['files'])==33
assert receipt['tar_sha256']==h((M.parent/'transfer.tar').read_bytes())
with tarfile.open(M.parent/'transfer.tar') as a:
    ms=a.getmembers()
    assert len(ms)==len(files)
    for f,r,t in zip(files,receipt['files'],ms):
        assert all(f[k]==r[k] for k in ('sha256','name'))
        assert t.name==r['name'] and t.size==r['bytes'] and t.size==f.get('bytes',t.size)
        assert h(a.extractfile(t).read())==f['sha256']
print('P6',h(M.read_bytes()),len(files),terminal['sha256'])
sys.path[:0]=[str(D/'code/cl1162_home'),str(D/'code/cl1064')]
import make_main_first as main,make_cl1058 as later,make_rearm_chain as arm
assert main is later.M is arm.M
site=obj(supp/'SITE_S08.json')
assert site['sets']=='/home/thsxw/wf_p7_cl1020/sets'
assert site['chain'].endswith('/waiter_s07_later')
independent={}
for sub,expect in [('main',main.build('seed',['08',str(M)],site)),('later',later.build('later',['08',str(M),'waiter_s07_later'],site)),('rearm',arm.build('08',dict(main.SITE,**site),dict(arm.MORE),None))]:
    for name,b in expect.items():
        key=sub+'/'+name
        print('pair',key,h(b),h(listing[key]))
        assert b==listing[key]
        independent[key]=b
assert set(independent)==set(listing)-{'dependencies.tsv'}
deps=list(csv.reader(io.StringIO(listing['dependencies.tsv'].decode()),delimiter='\t'))[1:]
assert all(len(r)==6 and r[0]=='241' for r in deps)
by={r[3]:r[2] for r in deps}
assert len(by)==len(deps)
for k,b in independent.items():
    if not P(k).name.startswith('step_'):continue
    target,=re.findall(rb"extractall\('([^']+)'\)",b)
    data,=re.findall(rb"fromhex\('([0-9a-f]+)'\)",b)
    with tarfile.open(fileobj=io.BytesIO(bytes.fromhex(data.decode()))) as a:
        for x in a.getmembers():
            assert x.isfile() and P(x.name).name==x.name
            s=h(a.extractfile(x).read())
            assert s==by[target.decode()+'/'+x.name]
            print('member',k,x.name,s)
pf=listing['main/preflight_241.sh']
params=listing['main/PREFLIGHT_PARAMS_S08.json']
assert bytes.fromhex(re.findall(rb"fromhex\('([0-9a-f]+)'\)",pf)[0].decode())==params
assert (h(params)+' 8;').encode() in pf and b"CUDA_VISIBLE_DEVICES=''" in pf
assert json.loads(params)['checkpoint_sha256']==terminal['sha256']
rel=listing['main/RELEASE_P7_S08.json']
assert listing['main/RELEASE_P7_S08.json.sha256'].decode().split()==[h(rel),'RELEASE_P7_S08.json']
assert json.loads(rel)['seed']==20261008 and json.loads(rel)['card']['min_free_mib']==22928
assert json.loads(listing['rearm/STEP_REARM_CHAIN.json'])['next'] is None
sets=(R/'destinations.tsv').read_text().splitlines()[1:]
assert len(set(sets))==len(sets)==13 and all(s.startswith(site['sets']+'/s08_') for s in sets)
results=re.findall(rb'^RESULT PASS [0-9]+/[0-9]+',(D/'records/generate_cl1204_01.txt').read_bytes(),re.M)
assert results==[b'RESULT PASS '+x for x in (b'9/9',b'11/11',b'5/5',b'4/4')]
print('FINAL PASS',len(listing),'files',len(independent),'regenerated in memory',len(deps),'dependency entries',len(sets),'destinations')
