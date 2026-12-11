from pathlib import Path
import datetime,hashlib,json,subprocess
D=Path(__file__).resolve().parent
T=D.parent.parent
dispatch=T/'cl849_cl286_revision12_capacity_resume'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for folder,stem,ending in [(dispatch,'DISPATCH_CL286_REVISION_12_CAPACITY_RESUME_r2','_2'),(dispatch/'s1','SUPPLEMENT_CL849_S1_FABLE_FINDINGS','_2'),(dispatch/'s2','SUPPLEMENT_CL849_S2_KEEP_EXIT_REWRITE','')]:
    doc=folder/(stem+'.md')
    rc=(folder/('CLAIMS_'+stem+ending+'.txt')).read_text(encoding='utf-8-sig')
    assert sha(doc) in rc and rc.strip().endswith('RESULT: PASS')
ssh=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30','thsxw@10.4.42.241']
jobs=[('gpu','nice -n 19 nvidia-smi',None),('stat','nice -n 19 /usr/bin/python3 -B -',(D/'remote_stat.py').read_bytes())]
with (D/'STAT_REQUEST_BEFORE.json').open('x') as f:json.dump(dict(time=datetime.datetime.now().astimezone().isoformat(),plan=sha(D/'MEASUREMENT_PLAN.txt'),program=sha(D/'remote_stat.py'),runner=sha(Path(__file__)),commands=[cmd for _,cmd,_ in jobs]),f)
for label,cmd,body in jobs:
    with (D/('STAT_'+label+'.stdout')).open('xb') as out,(D/('STAT_'+label+'.stderr')).open('xb') as err:
        p=subprocess.run(ssh+[cmd],input=body,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
    with (D/('STAT_'+label+'.rc')).open('x') as f:f.write(str(p.returncode))
    assert p.returncode==0,label
