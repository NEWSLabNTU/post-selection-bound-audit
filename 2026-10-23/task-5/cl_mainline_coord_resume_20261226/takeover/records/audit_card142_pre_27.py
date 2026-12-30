# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2002":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_cards_bytes27.json","cf03f1734c296e9f5b86554185a0319675f26ae47e2fd8540b90dcf6bef6614f"],"2008":["cl_mainline_coord_resume_20261226\\takeover\\records\\roles_cards_bytes27.json","e3964813a481df24701e8ca3f45484fc7c8cbdf6fadb11514821d1bac56f0f55"],"2011":["cl_mainline_coord_resume_20261226\\takeover\\PREP_CARDS_AND_NONLABEL_ID_20261227.md","7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2"],"2012":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_CARDS_AND_NONLABEL_ID_20261227.txt","c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22"],"2013":["cl_mainline_coord_resume_20261226\\takeover\\records\\prep_cards_bytes_sent27.json","04eaacc0e23a385c9e388336cb53930ef4209f9d60eb1779f95a9a405decd2c9"],"2016":["cl471_wayformer_training\\remote\\ssh142.py","03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d"],"2020":["cl1331_wf_nuplan_142\\card27_pc01\\card27_142.sh","df59daa9969319b4edcd2362a6a84790dbbe01b65e9dead2a14e0ad8c6780f96"],"2021":["cl_mainline_coord_resume_20261226\\takeover\\records\\note142_card27.json","be7a43234e5c939da08b8bdbe4d6b371e0b3e8043aef6d4e6e02b253ceb49dbf"]}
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
m=json.loads(buf[2021])
check("142 role",m["thread"],next(z["id"] for z in json.loads(buf[2008]) if z["role"]=="wf142"))
check("142 original digest",sha(buf[2020]) in m["text"],True)
check("entire two-line command",lines(2020),["nvidia-smi -i 0 --query-gpu=index,name,memory.used,utilization.gpu --format=csv || exit $?","LC_ALL=C df -B1 --output=avail,iavail /tmp3"])
mark(2016,9,"10.2.15.142")
mark(2016,33,"read_bytes()")
mark(2016,44,"known_hosts_142")
mark(2016,52,"meta.update(")
print('Transmitted raw only. No remote process invoked here.')
check('after',own(),sys.argv[1])
print('RESULT: PASS')
