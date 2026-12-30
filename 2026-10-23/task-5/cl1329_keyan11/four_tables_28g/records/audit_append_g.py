from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent.parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)

import re,json,ast,collections
catalog={
 "932": [
  "request28g_wf.sh",
  "ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f"
 ],
 "933": [
  "receive_g_wf.py",
  "7751cfdddcf987722d6fc65337698d58c2abdeba03036823f3cf27c3b65cd695"
 ],
 "934": [
  "synthetic_g_wf.py",
  "5f9a587910131801ab1b6b984ce8a4f1abc96620e22af79564fb181d27ea6a5c"
 ],
 "935": [
  "check_g_wf.py",
  "6c9b3a07546f7621b553c7aab2a842404e36b1e57fead22af651be65f66f2f3f"
 ],
 "944": [
  "records/session_g.json",
  "f7dc161236436caa1bf7f82dbd266c643ca331286e2f58f363e6dec7116a9a38"
 ],
 "945": [
  "audit_g.py",
  "7c3444bfa2b8fc9efc005c6ee9e3fe88cde803fbcd164e6d35476e60762b9531"
 ],
 "946": [
  "records/audit_g.txt",
  "7b9e7d174b95441acb4bc718922697bf2f38cabd65861dcc8cd9249effccde12"
 ],
 "969": [
  "records/ordinary_once_g.json",
  "67759cb9ebfdffa0dea0af5d4a7dcc674149278696a8dd84b718ad36befda6fe"
 ],
 "973": [
  "records/page_fixed_g.js",
  "7a6b77dc87c84109ac887f3b4e9d8800528baaa435a9ed7295a4041aac1dba4b"
 ],
 "974": [
  "records/net_zero_g.py",
  "f0f6d83abe398cb7bb8235ebb554fb1718fdfcfe3bedf855fcc18600ee35fa72"
 ],
 "975": [
  "records/net_zero_g.txt",
  "e3962d932faac0e367410c016b90adba108c81de44485d989b0b9ae919479797"
 ],
 "976": [
  "records/net01_command.json",
  "120dedaa97ffb3bafc4997e61808fabb97e63f4e1f2b7ac2c1366cb92766ed5e"
 ],
 "977": [
  "records/net_end_g.py",
  "1b5a1616897b932341bfd26974ea6dacca494b84c27ce283eb228369cb987038"
 ],
 "978": [
  "records/net_end_g.txt",
  "4ec97fe2b5d74e8a5054c393b933f20bbc3a02825f496f9b2436772c4a7b32e6"
 ],
 "979": [
  "receive_g_resume.py",
  "4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01"
 ],
 "988": [
  "records/test_resume_g.py",
  "169001c042bdf52c1221bd52cca84c9525b9e0577df439703b597c8fc4d15d94"
 ],
 "989": [
  "records/gate_local_g.py",
  "fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8"
 ],
 "990": [
  "records/PLAN_RESUME_G.md",
  "898e0f0e49cb4a292d5fad9e2f9b3847d8dd7af8ae1309c5e1195597ef309502"
 ],
 "991": [
  "records/CLAIMS_PLAN_RESUME_G.txt",
  "0a3381a6247e604fa078200a99fd1a47dac5d8b7bf7b45509fda7510bc6a757f"
 ],
 "992": [
  "records/gate_resume_plan.txt",
  "e35e9884dac90c4afa40fc0921bc9535f0fc28b1ddc7a00aef26e7b8957e18e0"
 ],
 "993": [
  "records/test_resume_g.txt",
  "49e8ab03107ff04a2bd6319845263b24a686d1be6451d8aa0ef9a05ce5107226"
 ],
 "994": [
  "records/session_append_g.json",
  "0624f57f6c6a9b97eb54e75363ea3afd294ab55785817f9ce26a6fc3318599e5"
 ]
}
external={
 "854": "cl131_post_seed2_tools/phase_b/ssh_log.py",
 "980": "cl_mainline_coord_resume_20261226/takeover/W28G_NET01_AND_LOCAL_RECOVERY.md",
 "981": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_W28G_NET01_AND_LOCAL_RECOVERY.txt",
 "982": "cl131_post_seed2_tools/phase_b/ssh_log/12758_10.4.42.241/meta.json",
 "983": "cl131_post_seed2_tools/phase_b/ssh_log/12758_10.4.42.241/request.txt",
 "984": "cl131_post_seed2_tools/phase_b/ssh_log/12758_10.4.42.241/stdout.txt",
 "985": "cl131_post_seed2_tools/phase_b/ssh_log/12758_10.4.42.241/stderr.txt",
 "986": "cl_mainline_coord_resume_20261226/takeover/check_w28g01_transport.py",
 "987": "cl_mainline_coord_resume_20261226/takeover/records/check_w28g01_transport.txt"
}
print('Source: own Codex thread, W28G only. Incremental scan includes commands and patch events recorded since original audit through test_resume_g.py. No tool results in thread snapshot.')
for c,(name,pin) in catalog.items():
    ck('C'+c+' '+name,hashlib.sha256((D/name).read_bytes()).hexdigest(),pin)
prior=json.loads((R/'session_g.json').read_bytes())
raw=json.loads((R/'session_append_g.json').read_bytes())
ck('thread',raw['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',raw['turns'],["01a2bb92-0e95-7a30-bb8d-1f2aaeed686d","01a2bb90-7d44-7e93-8a2c-39d00ccddc15","01a2bb8d-3645-7ab0-8856-94af01bf6f29","01a2bb86-8070-74e3-b15a-7177393d50dc","01a2bb7f-8aef-73f1-94a2-8b79face6bf2"])
ck('start',raw['turns'][-1],raw['first'])
pages=raw['pages']
targets=raw['turns']
pos=0
body=[]
for i,tid in enumerate(targets):
    p=pages[pos]
    ck('turn cursor '+str(i),p['q'],{'cursor':prev} if i else {})
    prev=p['prev']
    part=[]
    while True:
        ck('turn '+str(pos),p['tid'],tid)
        print('page',pos,'format',p['keys'],'size',len(p['items']),'continued',bool(p['more']))
        part.insert(0,p['items'])
        pos+=1
        if not p['more']:break
        ck('item cursor '+str(pos),pages[pos]['q'],{'itemCursor':p['more']})
        p=pages[pos]
    body.insert(0,[x for group in part for x in group])
ck('all pages accounted for',pos,len(pages))
events=[x for b in body for x in b if x['type'] in ('commandExecution','fileChange')]
ck('command/change duplicate IDs',len(events)-len(set(x['id'] for x in events)),0)
print('item types',collections.Counter(x['type'] for b in body for x in b))

base={x['id']:x for p in prior['pages'] for x in p['items'] if x['type'] in ('commandExecution','fileChange')}
ck('prior events all present with same contents',sum(x==base.get(x['id']) for x in events),len(base))
events=[e for e in events if e['id'] not in base]
print('INCREMENTAL RAW SCAN',len(events))
unsafe=re.compile(r'(?i)(?:^|[\s;|&\x22\x27])(?:remove-item|remove-itemproperty|clear-content|set-content|move-item|rm|mv|rmdir|del|erase|rd|sudo|kill|taskkill|shutdown|stop-process|pkill|git\s+(?:clean|reset|push)|format-volume)(?=\s|$)')
direct=re.compile(r'(?i)(?:^|[\s;|&\x22\x27])(?:ssh|scp|sftp|rsync|curl|invoke-webrequest|invoke-restmethod)(?=\s|$)')
report=collections.Counter()
bad=[]; links=[]; calls=[]; failures=[]
for i,x in enumerate(events,1):
    if x['type']=='fileChange':
        for z in x['changes']:
            path=Path(z['path']).relative_to(D)
            report['change']+=1
            print(i,'工具',x['id'],z['kind']['type'],path,x['status'])
            if z['kind']['type'] not in ('add','update'):bad.append(i)
        continue
    report['shell']+=1
    cmd=x['command']
    plain=cmd.split(' -Command ',1)[-1]
    if unsafe.search(plain):bad.append(i)
    if direct.search(plain):links.append(i)
    if 'ssh_log.py' in plain and 'nvidia-smi --help' in plain:calls.append((i,plain))
    if re.search(r'receive_g_(wf|resume)\.py\s+W28G-01',plain):links.append(i)
    if x['exitCode']!=0:failures.append((i,x['exitCode']))
    print(i,'工具',x['id'],'rc',x['exitCode'],plain)
ck('destructive commands or deletes',bad,[])
ck('raw direct transport commands',links,[])

ck('single extra wrapper invocation for help',len(calls),1)
print('help command',calls[0][1],'signed command',json.loads((R/'net01_command.json').read_bytes())['cmd'])
print('commands and changes',report,'retained nonzero shell exits',failures)
print('Extra bound tool operations, static action sites')
for k,(name,h) in catalog.items():
    if not name.endswith('.py') or int(k)<974:continue
    for node in ast.walk(ast.parse((D/name).read_bytes())):
        if isinstance(node,ast.Call):
            last=getattr(node.func,'attr',getattr(node.func,'id',None))
            if last in {'run','Popen','system','remove','rmdir','unlink','rename','move','rmtree','write_text','write_bytes','exec','open','mkdir','write_new'}:
                print('工具','C'+k,name,node.lineno,last)
print('BINDINGS supplement: C946 covers prior snapshot. Section 3 = station and transport, 4 = scan, 5 = local recovery.')
for k,p in external.items():
    print('工具' if k=='986' else '前提 第3条','C'+k,p)
for k,(p,h) in catalog.items():
    n=int(k)
    if n in (944,946,973,994):use='前提 第4条'
    elif n in (932,933,969,975,976,978):use='前提 第3条'
    elif n in (934,935,979,990,991,992,993):use='前提 第5条'
    else:use='工具'
    print(use,'C'+k,p)
print('前提 第3条 records/claimed_g.json retained, records/admin_g.json absent by C946 directory entry check, no substitute. Original receiver unconfirmed number now resolved separately by C975.')
for n,t0,t1,request,lines in [(12758,'15:34:24','15:34:39','C932 request28g_wf.sh',51),(12759,'15:37:29','15:37:44','C976 nvidia-smi --help >/dev/null',1)]:
    print('前提 第3条 2026-12-28 Taipei',t0,t1,request,'SSH connection timeout, no station observation')
    for f,scope in [('request.txt','L1-'+str(lines)),('stdout.txt','empty'),('stderr.txt','L1'),('meta.json','L1-10')]:
        print('前提 第3条',str(Path(external['854']).parent/'ssh_log'/(str(n)+'_10.4.42.241')/f),scope)
for leaf in ('claimed_g_resume.json','admin_g_resume.json'):
    print('工具 第5条 records/synthetic_resume_only/'+leaf,'isolated. Production names absent by C993.')
for p in ('cl958_reviewer_tools_v6/r3/commit_gate.py','cl958_reviewer_tools_v6/r3/review_rules.py','records/audit_append_g.py','records/audit_append_g.txt','records/gate_handoff_g.txt'):print('工具',p)
print('Uncovered by automated enumeration after cutoff: own snapshot serialization, this scan and output, local handoff writing and gate. See handoff for manual supplement.')
print('RESULT: PASS')
