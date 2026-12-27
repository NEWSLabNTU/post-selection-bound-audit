# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"1940":["cl1329_keyan11\\b2_1226\\pc_identity_241_1227\\request_w4id01.sh","23bd27d3c2e0020f1d3aea6e822c2b60ebc4b26c858ed7a2e59fed258b47d39e"],"1960":["cl1329_keyan11\\b2_1226\\pc_identity_241_1227\\REVIEW_W4ID241_1227_01_PC_r2.md","973555a268514b5956122dc8ab6dfa3c60c887343c57553c47e358e06fd5434d"],"1961":["cl1329_keyan11\\b2_1226\\pc_identity_241_1227\\CLAIMS_REVIEW_W4ID241_1227_01_PC_r2.txt","29256c8add186d1445dc605ceebfbc35aecc1af0c65e1a82f9470b3874b62b10"],"1962":["cl_mainline_coord_resume_20261226\\takeover\\records\\dense_owner_status_w4id_27.json","21260242f4ab96ea2b6464b4565ddb5a6aa6def79c6be81eddc284463a9fb0c8"],"1964":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12750_10.4.42.241\\request.txt","acc5b2f0943c37e6f088771a06dce36769a4233d089becaa38a4d2cae979576e"],"1965":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12750_10.4.42.241\\meta.json","d7d85a404b280900f80d437c0b51f4ad4b673c84b4450c97a25f551330b1f218"],"1966":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12750_10.4.42.241\\stdout.txt","92ce1889c09c0a3989bd8ad64716dbd6270afb4b94298bfd65ccc612e0fc5b69"],"1967":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12750_10.4.42.241\\stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"1969":["cl_mainline_coord_resume_20261226\\takeover\\records\\accept_id241_27.txt","3b883d3f6200d1278d0809a27035644d032c5219259af9b805f0e4998dea8dd8"],"1970":["cl1329_keyan11\\b2_1226\\pc_identity_241_1227\\RECEIPT_W4ID241_1227_01_PC.md","a816884bfbc807ccb28a5b727016ff908c73870e28c064454f943c428b4b7a10"],"1971":["cl1329_keyan11\\b2_1226\\pc_identity_241_1227\\CLAIMS_RECEIPT_W4ID241_1227_01_PC.txt","98ffc501a1cad9c5462ca813b6b31cbe31915f25f74bef2e6bdbf41fb16ab8eb"],"1972":["cl1329_keyan11\\b2_1226\\pc_identity_241_1227\\records\\audit_w4id01.txt","8dd2b1b02c38db8784b53b5248b897ea5bd59d2229f7d48c0e2eb44a59f2b27d"],"1973":["cl_mainline_coord_resume_20261226\\takeover\\records\\return_w4id_27.json","cb2a229ea8f685511d28e28fcc89cdfcb129977b02ba8f2dc7ddf7f9c50e4c48"]}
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
import re
rc(1970)
rc(1960)
m=json.loads(buf[1973])
check("executor",m["thread"],"01a279ce-2ada-7b43-a86a-dfd5b1985e6f")
for n in [1960,1961,1970,1971,1972]:
    check('delivered '+str(n),sha(buf[n]) in m["text"],True)
check('claim header',lines(1971)[2],'claims: 70 (deferred to executor: 0)')
refs=[s.split(" | ") for s in lines(1970) if re.match(r'^C\d+ \| sha \| ',s)]
check('hashed',len(refs),69)
check('unique',len({r[0] for r in refs}),69)
check('status-only',lines(1971)[72].startswith("N01 NOCODE "),True)
for tag,kind,path,h in refs:
    suffix=path[3:]+" expected "+h+" | observed "+h+" | MATCH"
    check(tag+" declaration and receipt",sum(s.startswith(tag+" "+kind+" ") and s.endswith(suffix) for s in lines(1971)),1)
for n in (1940,1960,1961,1964,1965,1966,1967,1972):
    check("embedded original "+str(n),sum(p[3:]==pins[str(n)][0] and h==sha(buf[n]) for _,_,p,h in refs),1)
check("audit",lines(1972)[-1],"exit observed 0 expected 0")
check("same wrapper",lines(1969)[-1],"RESULT: PASS")
rows=lines(1970)
for k,code in enumerate(['A1','A2','A3','A4','A5','AC','N1','N2','N3']):
    check('observed '+code,lines(1966)[k],'W4ID241_1227_01 '+code+' MATCH')
    check('receipt '+code,sum(s.startswith('| '+code+' |') and '在且摘要相符' in s for s in rows),1)
for name in ('AutoBot','NDPNet','Wayformer','DenseTNT'):
    for seed in ('06','07','08'):
        token=name+' '+seed
        check(token,sum(s.startswith('| '+token+' |') for s in rows),1)
d=json.loads(buf[1962])
check("dense owner",d["thread"],"01a2747b-aabd-7103-94aa-b78314d8e14e")
for phrase in ("06、07、08 状态一致","原时点已证","当前在站状态均未核实","原停点不变"):
    check("status only "+phrase,phrase in d["text"],True)
check("after",own(),sys.argv[1])
print("RESULT: PASS")
