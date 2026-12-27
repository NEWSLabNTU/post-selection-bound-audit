from c11 import *
import subprocess as sp,os,datetime as dt,urllib.request as u,urllib.error as e
if not __debug__:raise RuntimeError()
repo=T/'cl141_timestamp_repo/repo'
url='https://github.com/YatmingLuk/agent-selection-audit-registrations.git'
base='34690cedc2ed68b18909d01836ab83c54db509bb'
name='CL1311_Wayformer_WOMD_v0_6'
target='refs/heads/main'
now=lambda:dt.datetime.now().astimezone().isoformat()
verify()
assert h(D/'OWNER_WF_CL1311.txt')=='9882bd1dc734a2e6ea7846c8d3b9f9d96fe20ecb970ba4ac3eb62316d1928b27'
assert h(D/'WFT_RECEIVED.txt')=='7a1cc0b3e43832ef926ae4577758222f4a4da4bc0bbecfadc5f4a017892397de'
w=T/'cl1311_wf_origin/WF_T_RECEIPT_CL1311.json'
assert h(w)=='1c0306a8b210ad44454a2c3b4e3b5c1601fe1fa0f20644523bc28ce914c186f5'
assert j(w)['status']=='ACCEPTED_PUBLIC_ONLY' and all(h(T/f)==d for f,d in j(w)['sha256_relative_to_T5'].items())
src=re.findall(r'\x60([^\x60]+)\x60 \| \x60([a-f0-9]{64})\x60',t(p(19)))
assert len(src)==41 and all(h(T/f)==d for f,d in src)
review=claims(p(16))['C008'][0]
assert h(p(19)) in t(review) and 'scientific text — PASS' in t(review)
assert all(h(f)==d for f,d in claims(p(16)).values())
def git(*args,at=repo):
 return sp.run(['git','-C',str(at),'-c','push.followTags=false','-c','push.recurseSubmodules=no',*args],env=dict(os.environ,GIT_TERMINAL_PROMPT='0',GCM_INTERACTIVE='Never'),check=True,capture_output=True,timeout=120).stdout
def txt(*args,at=repo):return git(*args,at=at).decode().strip()
def remote(rev):
 assert txt('ls-remote','--exit-code',url,target)==rev+'\t'+target
 print('REMOTE',now(),rev,flush=True)
def clean():
 assert not txt('status','--porcelain','--untracked-files=all')
 assert txt('symbolic-ref','HEAD')==target and txt('config','--get','core.autocrlf')=='false'
 assert txt('rev-parse','--show-toplevel')==repo.as_posix()
 for args in [[],['--push']]:assert txt('remote','get-url',*args,'--all','origin')==url
def access():
 try:u.urlopen(url+'/info/refs?service=git-upload-pack',timeout=10)
 except e.HTTPError as ex:
  assert ex.code==401 and ex.headers.get('x-github-request-id')
  print('UNAUTHENTICATED_GIT_HTTP',ex.code,now(),flush=True)
 else:raise RuntimeError('public access unexpected')
witness=('CL1311 Wayformer WOMD v0.6\nOwner approval recorded 2026-12-16 Asia/Taipei after the training seal and independent scientific review.\nOnly the exact scientific text is registered. Historical disclosures in section 7 apply. No operational authority is conveyed.\nModule SHA-256 '+h(p(19))+'\nIndependent scientific review SHA-256 '+h(review)+'\n').encode('ascii')
payload={p(19).name:p(19).read_bytes(),'ATTESTATION.txt':witness}
payload['SHA256SUMS.txt']=''.join(hashlib.sha256(buf).hexdigest()+'  '+f+'\n' for f,buf in payload.items()).encode()
files={name+'/'+x:y for x,y in payload.items()}
def checktree(at,rev):
 assert txt('rev-parse','HEAD',at=at)==rev and txt('show','-s','--format=%P',rev,at=at)==base
 assert txt('diff','--name-status','--no-renames',base,rev,at=at).splitlines()==sorted('A\t'+k for k in files)
 for k,b in files.items():assert git('show',rev+':'+k,at=at)==b
 assert git('show','-s','--format=%an <%ae> %cn <%ce>',rev,at=at)==git('show','-s','--format=%an <%ae> %cn <%ce>',base,at=at)
 print('TREE_AND_IDENTITY_VERIFIED',rev,base,txt('show','-s','--format=%cI',rev,at=at),h(p(19)),flush=True)
act=sys.argv[1]
clean()
if act in ['inspect','commit']:
 assert txt('rev-parse','HEAD')==base and not (repo/name).exists() and not txt('ls-tree',base,'--',name)
 author=txt('var','GIT_AUTHOR_IDENT').rsplit(' ',2)[0]
 assert author==txt('var','GIT_COMMITTER_IDENT').rsplit(' ',2)[0]==txt('show','-s','--format=%cn <%ce>',base)
 access(); remote(base)
 for k,b in files.items():print(k,len(b),hashlib.sha256(b).hexdigest())
 if act=='inspect':sys.exit()
plan=D/'PLAN_PUSH_CL1311_r2.md';r=t(D/'CLAIMS_PLAN_PUSH_CL1311_r2.txt')
assert r.strip().endswith('RESULT: PASS') and h(plan) in r and h(Path(__file__)) in t(plan)
if act=='commit':
 (repo/name).mkdir()
 for k,b in files.items():
  with (repo/k).open('xb') as o:o.write(b)
 git('add','--',*files)
 assert txt('diff','--cached','--name-status').splitlines()==sorted('A\t'+k for k in files)
 for k,b in files.items():assert git('show',':'+k)==b
 git('commit','--only','-m','Register CL1311 Wayformer WOMD scientific module v0.6','--',*files)
 clean();checktree(repo,txt('rev-parse','HEAD'))
elif act=='push':
 rev=sys.argv[2];checktree(repo,rev);access();remote(base)
 print('PUSH_BEGIN',now(),flush=True)
 print(txt('push','--porcelain','--no-follow-tags','--recurse-submodules=no','origin',rev+':'+target))
 print('PUSH_END',now(),flush=True)
elif act=='verify':
 rev=sys.argv[2];remote(rev)
 out=W/'remote_verify'
 assert not out.exists()
 git('clone','--no-checkout','--depth=2','--single-branch','--branch','main','--no-tags',url,str(out),at=W)
 assert txt('remote','get-url','origin',at=out)==url
 checktree(out,rev);clean();assert txt('rev-parse','origin/main')==rev
 print('VERIFIED_AT',now())
else: raise ValueError()
