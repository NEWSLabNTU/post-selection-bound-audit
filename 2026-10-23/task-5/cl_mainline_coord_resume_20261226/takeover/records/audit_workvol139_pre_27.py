# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"2002":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_cards_bytes27.json","cf03f1734c296e9f5b86554185a0319675f26ae47e2fd8540b90dcf6bef6614f"],"2011":["cl_mainline_coord_resume_20261226\\takeover\\PREP_CARDS_AND_NONLABEL_ID_20261227.md","7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2"],"2012":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_CARDS_AND_NONLABEL_ID_20261227.txt","c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22"],"2120":["cl829_mtr_formal_training_entry\\exec\\pc139_scope_1227\\CARD27_139_RO.txt","c1fbfbab44bc722f83e1ad925e03d7068ad7311620d6e67f682b7294b3ba22aa"],"2121":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\link08prod\\contact08.py","7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33"]}
buf={}
for i,(f,h) in pins.items():
    b=Path(f).read_bytes()
    check(i,sha(b),h)
    buf[int(i)]=b
def lines(k):
    return buf[k].decode('utf-8-sig').strip().splitlines()
def rc(k):
    s=lines(k+1)
    check('receipt:'+str(k),s[1].split()[-1],pins[str(k)][1])
    check('result:'+str(k),s[-2:],['flags: 0','RESULT: PASS'])
def mark(i,l,term):
    check(str(i)+':'+str(l)+' '+term,term in buf[i].decode('utf-8-sig').splitlines()[l-1],True)

rc(2011)
check('request length',len(buf[2120]),757)
mark(2120,1,'-i 0 --query-gpu=index,name,memory.used,utilization.gpu')
mark(2120,2,'newslab-server139')
mark(2120,5,'("/home/thsxw","/mnt/wd/thsxw","/var/tmp")')
mark(2120,9,'os.O_NOFOLLOW')
mark(2120,12,'os.fstatvfs(fd)')
mark(2121,16,'def deliver(tag,cmd,b=')
mark(2121,20,'thsxw@10.4.42.139')
mark(2121,20,'StrictHostKeyChecking=yes')
mark(2121,24,'r.returncode or r.stderr')
check('no job or other readings',[q for q in ('proc/','query-compute-apps','os.listdir','getenv','read_bytes','ssh','resources()') if q in buf[2120].decode()],[])
check('after',own(),sys.argv[1])
print('RESULT: PASS')
