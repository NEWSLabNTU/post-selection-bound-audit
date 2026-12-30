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
 "9110": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30H.md",
  "9fa35504f01a4b782d90d84544bc7284000e9434d69e4f5d8f9805eee32af7ce"
 ],
 "9111": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30H.txt",
  "2a0c756dc45e1a51f8bc91f61abff90757f79d902a3cf5ae6dc57e9fd02cfcc3"
 ],
 "9300": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30I.md",
  "447881f1dd767bb298a995515c642c9f3f3d4e50272307022b53295f9c8f9bdf"
 ],
 "9301": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30I.txt",
  "3d2265c2149c08dd3f86b9cc654bb67de869b6a33d451941921986b8f804513e"
 ],
 "9302": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q08_30I_register.json",
  "eb476cceaef3e07bef3e3fa29eda1f454899d83b0859f3800db949c15d036db7"
 ],
 "9314": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/REVIEW_I.md",
  "051097366681fecf93a6db91831bd019a839c8bdad019b30aff2b754d1ba0c2a"
 ],
 "9315": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/CLAIMS_REVIEW_I.txt",
  "4b4dcf0981e7aba018a76b40485a198edd2d2693821d402e6fca9777cc0c347c"
 ],
 "9356": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/dispatch08i.ps1",
  "79460a3e7b69f47234ea3aa1777517ce7142bceffa35eb1d17c8816459e722b1"
 ],
 "9357": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/pack08i.py",
  "0dd0026ce2ac8bb4830605956cbf29813d5a835c33887e0b469af7a4173bb295"
 ],
 "9358": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/foreground08i.py",
  "aad8cd5ecced526d6f610e38f28064673427a5c258afb6bd64384d956e5da932"
 ],
 "9360": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/join08i.py",
  "14fce1e8ce55bbf9e51a1e8b168b498b69822987b9ac26b1894d3501a9cfddc1"
 ],
 "9411": [
  "cl_mainline_coord_resume_20261226/takeover/ND_RUN_30I.md",
  "e24b7bd8c66f10de0bd0894f9c21e6ff8acfc459dc051b5d9117cabd88a6e49f"
 ],
 "9412": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_RUN_30I.txt",
  "b83811c92c56992eefcfe92eaf4dc9e88924c4e3baeca2f10a3f9896eda58cbe"
 ],
 "9416": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/records/confirm08.txt",
  "2e7086358ae2e1ebc299479eb62fc557baf49ea444fcc22b3f7bebacde8629b9"
 ],
 "9421": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/CONFIRM_I.md",
  "6576a1d16f581cf5c8f5e0528f178ec89dedd6727a9c57a5e17b1e523930001d"
 ],
 "9422": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/CLAIMS_CONFIRM_I.txt",
  "9fa786c3663f4f045c1b7f5b0cd60ebff1695abc99374657af96df71760e4757"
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

doc=verified(9500,9501)
for l in raw(7012):print('discipline',l)
a={}
for row in raw(7013):
    if row.strip() and row.split()[0] in ('research-core','research-analysis'):
        name,h=row.split()
        read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
        print('version',name,h)
        a[name]=h
ck('both skills',sorted(a),['research-analysis','research-core'])
desc(9500,doc)
import json,ast
job='P12_ND_29Q09'
epoch=job+'_E30J'
audit='P12_ND_29Q_AUDIT09'
ck('job, first audit and epoch',all(k in doc[5] for k in (job,epoch,audit+' 第一笔')),True)
ck('no new launch authority','未经正式令不得发站' in doc[6],True)
current=cites(doc)
for a,b in [(8847,9411),(8848,9412),(8810,9356),(8807,9357),(8808,9358),(8663,9300),(8664,9301),(8556,9110),(8557,9111),(8667,9302)]:
    ck('prior binding '+str(a),current[a]==ref[str(b)],True)
for i,j in ((9411,9412),(9300,9301),(9110,9111),(9314,9315),(9421,9422)):
    t=verified(i,j)
    if i==9421: old=cites(t)
for i in (9356,9357,9358,9360,9416):
    ck('approved version '+str(i),ref[str(i)]==old[i],True)
ck('original local review only',raw(9416)[-1],'exit observed 0 expected 0')
now,prev=[json.loads('\n'.join(raw(i))) for i in (9502,9302)]
print('public change keys',sorted(k for k in set(now)|set(prev) if now.get(k)!=prev.get(k)))
ck('same shape',set(now)==set(prev),True)
ck('same booked resources',all(now[k]==prev[k] for k in ('placement','resources','row','cpu')),True)
ck('window and cpu',(now['admitted_ns'],now['last_check_ns'],now['expires_ns'],now['cpu']),(1798608376774082700,1798619399999999999,1798705800000000000,23))
ck('in admission window',now['row'][3]<=now['admitted_ns']<now['row'][4],True)
ck('scope expiry',now['expires_ns']==now['row'][4]+86400*10**9,True)
ck('new register',Path(ref['9502'][0]).name,job+'_30J_register.json')
ck('new registration fields',all(now[k]!=prev[k] for k in ('ref','generation','admitted_ns')),True)
oldcode='\n'.join(raw(9360))
def val(k):
    return ast.literal_eval(next(s.value for s in ast.parse(oldcode).body if isinstance(s,ast.Assign) and getattr(s.targets[0],'id',None)==k))
for key,other in [('BOOK30',8412),('FRAME30',8413)]:
    ck(key,val(key)==ref[str(other)][1],True)
ck('old cannot serve as 09',(val('ATTEMPT'),val('EPOCH')),('P12_ND_29Q08','P12_ND_29Q08_E30I'))
view(9360,'^def |frame_number==|trust\\[2\\]|independent|prior_receipts|proposed08|authenticated_review|original_sizes|augment',264,393)
view(8412,'^def |12873|generation=|admitted_ns|last_check_ns|expires_ns')
print('Prior proof is static only. No custody record, no debit, no audit port, no execution.')
print('RESULT: PASS')
