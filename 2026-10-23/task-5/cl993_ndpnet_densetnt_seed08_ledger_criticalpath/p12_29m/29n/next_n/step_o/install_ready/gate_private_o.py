"""Separate PC-only first receipt checks. No script call except original v6 on the private page."""
from pathlib import Path
import subprocess,sys,re,hashlib
D=Path(__file__).resolve().parent
if hashlib.sha256((D/'attachment_o.py').read_bytes()).hexdigest()!='ecf2d086e4118614bd7b86e44c30b6900963fed96d3b5c5bc0033845ede8648e':raise ValueError('program')
sys.path.insert(0,str(D))
from attachment_o import p,j,z,x,T,u,ISSUER,access,check_slot,eq,sha
def prepare():
    z.flags()
    check_slot()
    with x.locked() as (root,user):
        z.opening(root,user)
        page=access(root,user)
        support=u.section(user)
        p.folder(support,user)
        with p.held(support,user):
            p.write(support/u.DOC,page,user)
            raw=x.read(support,user,u.DOC)
            eq('full private readback',raw==page,True)
            p.write(support/'draft.sha',sha(raw).encode('ascii'),user)
            print('PREPARED PRIVATE ACCESS. Stored digest only in role.')
def gate():
    z.flags()
    with x.locked() as (root,user):
        z.opening(root,user)
        support=u.section(user)
        with p.held(support,user),p.held(support/u.DOC,user,False):
            h=x.read(support,user,'draft.sha').decode('ascii')
            eq('separate prior record',sha((support/u.DOC).read_bytes())==h,True)
            eq('original receipt unused',(support/u.RC).exists(),False)
            v=subprocess.run([sys.executable,'-B','-X','utf8',str(T/'cl958_reviewer_tools_v6/r3/gate_all.py'),
                str(support/u.DOC),'--t5',str(T),'--expect-sha',h],capture_output=True,stdin=subprocess.DEVNULL)
            for k,b in [('out',v.stdout),('err',v.stderr),('exit',str(v.returncode).encode('ascii'))]:
                p.write(support/('gate.'+k),b,user)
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
            p.write(support/'attested.json',j.wire(dict(document=h,receipt=sha(ack),issuer=ISSUER)),user)
            u.verify_attachment(user,root,ISSUER)
            eq('all ten original roles plus private receipt',True,True)
            z.opening(root,user)
    print('EXCLUSIVE SOFTWARE AUDIT ATTACHMENT PASS. No launch, no reservation.')
if __name__=='__main__':
    try:
        if sys.argv[1:]==[]:prepare()
        elif sys.argv[1:]==['gate']:gate()
        else:raise ValueError('mode')
    except BaseException as exc:
        print('private-item class',type(exc).__name__,getattr(exc,'winerror',None))
        raise SystemExit(1)
