"""Private re-review under original tool and identical rights. No transport."""
import sys,hashlib,re,subprocess,difflib,json
from pathlib import Path
D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,a,b):
    print(k,'observed=',a,'expected=',b,flush=True)
    if type(a)!=type(b) or a!=b:raise ValueError(k)
ISSUER='70d35b85b87624c0cfb12471f3a9eb2d7c78ae6ffdbaed1619c95d16422b8921'
PRIOR='dab0d589065065f1ece88eff924c3ec08268528b0d8991f5c05e206070411ca5'
eq('new issuer',sha((D/'issue_o_r2.py').read_bytes()),ISSUER)
sys.path.insert(0,str(D))
import issue_o_r2 as u
z,x,p,j,T=u.z,u.x,u.p,u.j,u.T
def prepare():
    z.flags()
    a=(D/'issue_o.py').read_bytes()
    b=(D/'issue_o_r2.py').read_bytes()
    eq('prior issuer',sha(a),PRIOR)
    orig=a.decode().splitlines()
    next_code=b.decode().splitlines()
    print('\n'.join(difflib.unified_diff(orig,next_code,'prior','review',n=0,lineterm='')))
    eq('only name binding lines',[n+1 for n,(s,t) in enumerate(zip(orig,next_code,strict=True)) if s!=t],[20,21,34,35,39])
    renames=[('INSTALL_ACCESS_DT29O.','INSTALL_ACCESS_DT29O_r2.'),('issue_o.py','issue_o_r2.py'),
             ('draft.sha','draft_r2.sha'),('attested.json','attested_r2.json')]
    def rename(text):
        for old,new in renames:text=text.replace(old,new)
        return text
    eq('unchanged current-duty logic',rename(a.decode()).encode()==b,True)
    with x.locked() as (root,user):
        z.opening(root,user)
        support=u.section(user)
        with p.held(support,user):
            prior=x.read(support,user,'INSTALL_ACCESS_DT29O.md')
            with x.inherited(support/'CLAIMS_INSTALL_ACCESS_DT29O.txt',user,False):
                ack=(support/'CLAIMS_INSTALL_ACCESS_DT29O.txt').read_text('utf-8-sig').splitlines()
            eq('old outcome retained',ack[-1],'RESULT: REFUSE')
            eq('previous linked',ack[1]=='draft sha256 after fill: '+sha(prior),True)
            eq('previous single reason',ack[-3]=='flags: 1' and ack[-2].startswith('line 5: expectation without claim tag'),True)
            rows=prior.decode().splitlines(keepends=True)
            eq('short sentence count',rows[4].count('software only, 180 seconds.'),1)
            revised=[rename(s).replace(PRIOR,ISSUER) for s in rows]
            revised[4]=rows[4].replace('software only, 180 seconds.','software only, 180 seconds [C01][C03][C13][C14].')
            print('private diff line numbers',[k+1 for k,(left,right) in enumerate(zip(rows,revised,strict=True)) if left!=right])
            eq('name edges',sum('issue_o_r2.py' in s for s in revised),4)
            eq('self-pin only',sum(ISSUER in s for s in revised),1)
            eq('attachment adjacency',all(any(n in s for s in revised) for n in (u.DOC,u.RC,'draft_r2.sha','attested_r2.json')),True)
            eq('access count',sum(s.startswith(('READ |','CHECK |','NOWRITE |','RUN |','WRITE |','FORBID |')) for s in revised),250)
            eq('binding count',sum(' | sha | ' in s or ' | exec | ' in s for s in revised),22)
            eq('execution count',sum(' | exec | ' in s for s in revised),10)
            page=''.join(revised).encode()
            p.write(support/u.DOC,page,user)
            raw=x.read(support,user,u.DOC)
            eq('new page readback',raw==page,True)
            p.write(support/'draft_r2.sha',sha(raw).encode('ascii'),user)
            print('Private digest preserved separately.')
def gate():
    z.flags()
    with x.locked() as (root,user):
        z.opening(root,user)
        support=u.section(user)
        with p.held(support,user),p.held(support/u.DOC,user,False):
            h=x.read(support,user,'draft_r2.sha').decode('ascii')
            eq('separate prior record',sha((support/u.DOC).read_bytes())==h,True)
            eq('original receipt unused',(support/u.RC).exists(),False)
            v=subprocess.run([sys.executable,'-B','-X','utf8',str(T/'cl958_reviewer_tools_v6/r3/gate_all.py'),
                str(support/u.DOC),'--t5',str(T),'--expect-sha',h],capture_output=True,stdin=subprocess.DEVNULL)
            for k,b in [('out',v.stdout),('err',v.stderr),('exit',str(v.returncode).encode('ascii'))]:
                p.write(support/('gate_r2.'+k),b,user)
            lines=v.stdout.decode('utf8','replace').splitlines()
            summary=[m.groups() for s in lines if (m:=re.fullmatch('SUMMARY entries=([0-9]+) refusals=([0-9]+)',s))]
            print('access counts',summary)
            if v.returncode:
                print('failure category only',[(i+1,s.split()[0]) for i,s in enumerate(lines) if s.startswith(
                    ('REFUSE','ERROR','FAIL','P1:','P2:','ACCESS','SUPERSEDED','COMMIT'))])
            eq('v6 execution',v.returncode,0)
            eq('access check',len(summary)==1 and summary[0][1]=='0',True)
            with x.inherited(support/u.RC,user,False):
                ack=(support/u.RC).read_bytes()
            obs=ack.decode('utf8').splitlines()
            eq('receipt',obs[-1],'RESULT: PASS')
            eq('correspondence',obs[1]=='draft sha256 after fill: '+h,True)
            eq('actual exec roles',sum(' exec ' in row and 'MATCH' in row for row in obs),10)
            p.write(support/'attested_r2.json',j.wire(dict(document=h,receipt=sha(ack),issuer=ISSUER)),user)
            u.verify_attachment(user,root,ISSUER)
            eq('all ten original roles plus private receipt',True,True)
            z.opening(root,user)
    print('EXCLUSIVE SOFTWARE AUDIT ATTACHMENT PASS. No launch, no reservation.')
