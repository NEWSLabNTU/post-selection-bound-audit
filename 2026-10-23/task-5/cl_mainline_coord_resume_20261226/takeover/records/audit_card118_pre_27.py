# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2002":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_cards_bytes27.json","cf03f1734c296e9f5b86554185a0319675f26ae47e2fd8540b90dcf6bef6614f"],"2008":["cl_mainline_coord_resume_20261226\\takeover\\records\\roles_cards_bytes27.json","e3964813a481df24701e8ca3f45484fc7c8cbdf6fadb11514821d1bac56f0f55"],"2011":["cl_mainline_coord_resume_20261226\\takeover\\PREP_CARDS_AND_NONLABEL_ID_20261227.md","7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2"],"2012":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_CARDS_AND_NONLABEL_ID_20261227.txt","c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22"],"2013":["cl_mainline_coord_resume_20261226\\takeover\\records\\prep_cards_bytes_sent27.json","04eaacc0e23a385c9e388336cb53930ef4209f9d60eb1779f95a9a405decd2c9"],"2040":["cl1332_mtr_nuplan_118\\card27_118_pc01\\card27_118.sh","d783fe4ce609c38e5ba4f61a69d2303f192ab885cf392846baed28a92591cdd5"],"2041":["cl_mainline_coord_resume_20261226\\takeover\\records\\note118_card27.json","626c83a1482bce51e57ee3f4203617527eb52435122b4c6f75641d469a9b14e5"],"2042":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py","93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6"],"2043":["cl820_labdrive_loader\\exec\\transport.py","4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3"]}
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
m=json.loads(buf[2041])
check("118 role",m["thread"],next(z["id"] for z in json.loads(buf[2008]) if z["role"]=="nu118"))
check("118 original digest",sha(buf[2040]) in m["text"],True)
check("entire two-line command",lines(2040),["nvidia-smi --query-gpu=index,name,memory.used,memory.free,memory.total,utilization.gpu --format=csv || exit $?","LC_ALL=C df -B1 --output=target,avail,iavail /home/thsxw /mnt/renegade"])
mark(2042,31,"raw.replace")
mark(2042,38,"open('xb')")
mark(2042,42,"ssh('118'")
mark(2042,42,"stderr=subprocess.STDOUT")
mark(2043,18,"10.2.15.118")
mark(2043,23,"CUDA_VISIBLE_DEVICES=")
mark(2043,40,"StrictHostKeyChecking=yes")
mark(2043,44,"SAFE_ENV + command")
check('after',own(),sys.argv[1])
print('RESULT: PASS')
