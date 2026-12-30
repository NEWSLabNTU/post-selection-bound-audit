from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[23]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name+' bound',hashlib.sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "5329": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ],
 "7012": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "7013": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "8412": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_30a.py",
  "ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e"
 ],
 "8413": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_frame_30a.py",
  "6fa97e6e44591fa37b17b44c7eb2dcc46f3b0e88683bdd298de0e421960f7e63"
 ],
 "8610": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ],
 "8826": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side/service_q3.py",
  "ccdb8079f9bac741e2407be4f7f1e72f92a52a21e602cdfd4a6ca3c5f4f085b0"
 ],
 "8926": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30J.md",
  "07303e4b77534dfd5a95673fdd59a47b0b8987d0f991552262552934bfb8f317"
 ],
 "8927": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30J.txt",
  "640e2aa7cfbe64263f2df8edc6849897c61ac2e5b33e5bfe4b3b614fd49fb41b"
 ],
 "8933": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_register_30j.txt",
  "b690b57b2df4f9a30ce778891715f528c1d6fdb0910cfeb506e214d670b1c7b5"
 ],
 "8934": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q09_30J_register.json",
  "dad093104bd8de833fb6ca8fcb8019697b17320be3f9ac7516551f28ae4e7c4d"
 ],
 "8953": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/foreground09.py",
  "7aba9759f721d0f8561d0dd10040db6e3a5be2c83b1035204d4f35bd4dcca8df"
 ],
 "8997": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/CONFIRM_J.md",
  "76127508fc0c0856d340b851087c8d78809261caa6a2124c3f6b82ad3c54af7a"
 ],
 "8998": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/CLAIMS_CONFIRM_J.txt",
  "de9a6ad8e5c1e3899f24c5aebba6ac212e33c9dacae544632beebf6310d121b0"
 ],
 "9004": [
  "cl_mainline_coord_resume_20261226/takeover/ND_RUN_30J.md",
  "d725fdc2c815bbce48fa59b922e893ce4327c99b712d7c4a8e4e032ce9caf4c4"
 ],
 "9005": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_RUN_30J.txt",
  "cc7be3e96be4906fce8bdc3b508c03e3fb43255b97c87ad016ac5d5db7fdb280"
 ],
 "9080": [
  "cl_mainline_coord_resume_20261226/takeover/ND09_ADMIN_30K_r4.md",
  "f6863da32724714b6fd0b01f87962175431cb326c2ef00bbf0640d85c1547cbc"
 ],
 "9081": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND09_ADMIN_30K_r4.txt",
  "6f8f14b9c281582b8a1e1b811c3efb0221093a901bbdcee437ac594ac2ec73e1"
 ],
 "9083": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/HANDOFF_ND_ADMIN09K.md",
  "9b43c41abcacab87b1fc453e78d8d7c7421318672dbca8307c02542f09d82771"
 ],
 "9084": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/CLAIMS_HANDOFF_ND_ADMIN09K.txt",
  "8ed0543d377b6978cc4f67259a0dd9914f026e53bf1184f9f37cc0e92ea13a57"
 ],
 "9353": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/nd_issue_30i.py",
  "223f2123a5596ace830610ccf940777128703b76dbff296252603d7a86e1582e"
 ],
 "9362": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side/service_q3.py",
  "ccdb8079f9bac741e2407be4f7f1e72f92a52a21e602cdfd4a6ca3c5f4f085b0"
 ],
 "9500": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30J.md",
  "07303e4b77534dfd5a95673fdd59a47b0b8987d0f991552262552934bfb8f317"
 ],
 "9501": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30J.txt",
  "640e2aa7cfbe64263f2df8edc6849897c61ac2e5b33e5bfe4b3b614fd49fb41b"
 ],
 "9502": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q09_30J_register.json",
  "dad093104bd8de833fb6ca8fcb8019697b17320be3f9ac7516551f28ae4e7c4d"
 ],
 "9506": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/records/proof09.txt",
  "c976c8b1d0e2a0111ce42b03a6d1d6c1cc1304184892a46000c22bbb74b9745a"
 ],
 "9513": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/foreground09.py",
  "7aba9759f721d0f8561d0dd10040db6e3a5be2c83b1035204d4f35bd4dcca8df"
 ],
 "9515": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/join09.py",
  "63356c8dd39e22cd383430c3aada922950fbf3543553b5638c10565756f94eaa"
 ],
 "9522": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/records/check09.txt",
  "7f07a950ed3dc6fe48c2b717242cac9f9595d3b555b2ee9782843ab467c38aa0"
 ],
 "9527": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/CONFIRM_J.md",
  "76127508fc0c0856d340b851087c8d78809261caa6a2124c3f6b82ad3c54af7a"
 ],
 "9528": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/CLAIMS_CONFIRM_J.txt",
  "de9a6ad8e5c1e3899f24c5aebba6ac212e33c9dacae544632beebf6310d121b0"
 ],
 "9800": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30L.md",
  "ba134d1f07f98330bf3d739b09aa883acff8ee6dd24e4024a9b919fa662cf941"
 ],
 "9801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30L.txt",
  "d1f21a2821f7b436e7b95da2a41f84de5004483acbf9abde4d8c064723182107"
 ],
 "9802": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_register_30l.py",
  "6a5600a368f92720f372d3f764703c2aa576e50765956aadef760f91e3405b29"
 ],
 "9803": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_register_30l.txt",
  "5f09da433b6b3fadc7e86143335e2162511cd5f9c70a724d9fa8282b60f79559"
 ],
 "9804": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q10_30L_register.json",
  "b2883a1e94d025dc3d544cf9dbda4c531372c15c35909f1aa5c49002ec773af1"
 ],
 "9805": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/l10/zero10.py",
  "9f8713ddd100193629f0d9c36cf2e78b5d813c1cd3f16d81c742feaada740170"
 ],
 "9806": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/l10/records/zero10.txt",
  "af6a973674a335a1624a051b6f9b2178e7620147dd253615c885f77b0280a285"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re
def clean(s):
    return re.sub(r'(?i)\b[a-f0-9]{24,}\b|(?:[A-Za-z]:[\\/]|/(?:home|mnt|root|opt|srv|var|tmp|scratch|data)/)\S+|(?:[a-z0-9_.\-]+[\\/]){3,}[\w./\\\-]+','<held>',s)
def cites(doc):
    return {int(v[0][1:]):[v[2].replace(chr(92),'/').removeprefix('T5/'),v[3]] for l in doc if ' | sha | ' in l and l.startswith('C') for v in [l.split(' | ')]}
def install(i,pair):
    ref[str(i)]=pair
    print('bind',i,pair[0],pair[1])
def desc(i,doc,show=lambda s:True):
    for n,l in enumerate(doc,1):
        if l.startswith(chr(96)*3+'claims'):break
        if l and show(l):print('note',i,n,clean(l))
    print('pointers',i,[(k,Path(p).name) for k,(p,h) in cites(doc).items() if p.endswith(('.md','.py','.tsv','.sh','.ps1'))])

def local(i,p):
    ck('named '+p.name,p.is_file(),True)
    install(i,[p.relative_to(T).as_posix(),hashlib.sha256(p.read_bytes()).hexdigest()])
def line(i,n,l):print('line',i,n,clean(l)[:390])
def view(i,pattern='',start=1,stop=5000):
    for n,l in enumerate(raw(i),1):
        if n>=start and n<=stop and l.strip() and re.search(pattern,l):line(i,n,l)

import ast,json
doc=verified(9800,9801)
ck('zero',raw(9806)[-1],'exit observed 0 expected 0')
job='P12_ND_29Q10'
audit='P12_ND_29Q_AUDIT10'
epoch=job+'_E30L'
ck('unique names in order',all(k in doc[5] for k in (job,epoch,audit+' 第一笔')),True)
ck('no live grant','不得接站、试投或开实件' in doc[6],True)
c=cites(doc)
for i in [7012,7013,8926,8927,8933,8934,8997,8998,9004,9005,9080,9081,9083,9084,8826,8610,8953]:
    ck('basis '+str(i),c.get(i)==ref[str(i)],True)
for x,y in [(8926,9500),(8927,9501),(8934,9502),(8997,9527),(8998,9528),(8826,9362),(8610,5329),(8953,9513)]:
    ck('previous source '+str(x),c[x]==ref[str(y)],True)
for i,j in ((9004,9005),(9080,9081),(9083,9084),(9527,9528)):
    t=verified(i,j)
    if i==9083:
        for n,l in enumerate(t,1):
            if l.startswith(chr(96)*3+'claims'):break
            if any(k in l for k in ('deny_imports','listdir','scandir','枚举','拒绝','父子','子进程')):line(i,n,l)
    if i==9527:
        for k in (9506,9513,9515,9522,8412,8413,9353):
            ck('prior decision '+str(k),cites(t)[k]==ref[str(k)],True)
for i in (9506,9522):
    li=raw(i)
    ck('prior confirmed proof '+str(i),li[-1]=='exit observed 0 expected 0' and 'RESULT: PASS' in li,True)
row,prev=[json.loads('\n'.join(raw(i))) for i in (9804,9502)]
log=raw(9803)
ck('evidence stat',log[4],'rc=0')
ck('public record match',log[3].split()==[job,str(row['admitted_ns']),str(row['admitted_ns']),str(row['expires_ns']),str(len((T/ref['9804'][0]).read_bytes())),ref['9804'][1]],True)
ck('same projection shape',set(row)==set(prev),True)
ck('changed only',sorted(k for k in row if row[k]!=prev[k]),['admitted_ns','generation','ref'])
tag=hashlib.sha256(json.dumps((row['row'][0],row['cpu'],row['generation']),allow_nan=False,separators=(',',':')).encode()).hexdigest()
ck('allocation generation ref',row['ref']==tag,True)
ck('time ns',(row['admitted_ns'],row['last_check_ns'],row['row'][4],row['expires_ns']),(1798610943111245000,1798619399999999999,1798619400000000000,1798705800000000000))
ck('within scheduled range',row['row'][3]<=row['admitted_ns']<=row['last_check_ns'],True)
r=row['resources']
ck('cell and cap',(row['row'][:3],row['cpu'],r['allocated_bytes'],r['wall_ns']),(['NDPNet',86400,32<<30],23,32<<30,86400*10**9))
ck('tasks, threads, temp, inodes',(r['tasks'],r['threads'],r['scratch'],r['inodes']),(8,8,192<<20,384))
reg='\n'.join(raw(9802))
ck('original 12873 registration only','F.receive(number=12873,' in reg and job in reg and 'Allocation projection only' in log[2],True)
t='\n'.join(raw(9515))
def val(k):return ast.literal_eval(next(z.value for z in ast.parse(t).body if isinstance(z,ast.Assign) and getattr(z.targets[0],'id',None)==k))
ck('09 is not 10',(val('ATTEMPT'),val('EPOCH')),('P12_ND_29Q09','P12_ND_29Q09_E30J'))
ck('reference book, frame, signer',[val(k) for k in ('BOOK30','FRAME30','ISSUE30')]==[ref[str(k)][1] for k in (8412,8413,9353)],True)
for k in (8826,8610,8953):
    view(k,r'^def |deny_imports|scandir|os\.listdir|enumerat|add[a-z]*hook|fork\(|wait4\(|waitpid\(|\.iterdir\(')
print('Only static sources and administrative facts. No issue or request.')
print('RESULT: PASS')
