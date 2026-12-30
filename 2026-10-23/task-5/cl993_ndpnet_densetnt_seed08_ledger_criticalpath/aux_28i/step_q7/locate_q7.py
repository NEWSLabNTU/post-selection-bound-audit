"""Read only named public source lines, no imports of subject code and no trial runs."""
from pathlib import Path
import sys, hashlib, re
D=Path(__file__).resolve().parent
T=D.parents[2]
def sha(b):return hashlib.sha256(b).hexdigest()
def check(name,actual,expected):
    print(name,"observed",actual,"expected",expected,flush=True)
    if actual!=expected:raise ValueError(name)
check("pinned reader",sha(Path(__file__).read_bytes()),sys.argv[1])
bind=[["order","cl_mainline_coord_resume_20261226/takeover/AUX_NEXT_29Q7.md","9db761439fcf47f4a6c25e135e0c031294374426a0d6af38b0020c03a0c6ea41","C01"],["ack","cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_NEXT_29Q7.txt","cccb9a09dfe81d22c6432de0bebb1e795ddc8662a443af06ab4a6743c76aa658","C02"],["v4","cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd","C03"],["w10","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_w10_index28/W10_HANDOFF_28.md","c5b3641bcb096c763980a2331135c103f27334ebb718f85b4e45d1bfc87fc0d7","C04"],["w10ack","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_w10_index28/CLAIMS_W10_HANDOFF_28.txt","19ad718a5e71c53c109493967ddb05d74dba0a77c7411365ea1b763bd2cdde28","C05"],["iC05","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_W10_28h/HANDOFF_W10_PORT_28H.md","0a26731a18b69ba1b540d4f02200587323366dd3c012e42bf5675e84c641af4c","C06"],["iC06","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_W10_28h/CLAIMS_HANDOFF_W10_PORT_28H.txt","a1a66254a10620f65ddd7bad2ea10a144675fa32c30d2f61b25a73a735568bd3","C07"],["w10ip","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_28i/HANDOFF_DENSE_28I_r2.md","b7da1bf97d3674cebbf0d378a7dcae69f8ceb15a46dd206b9b633c5633934738","C08"],["w10ia","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_28i/CLAIMS_HANDOFF_DENSE_28I_r2.txt","6b04ea54b25573e1859e3c5a625b135bbc98ee99a0be8e5b2691f9ff4a3023ce","C09"],["recvI","cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28I.md","b196adf8f934f7ed1f4fd98c8c6984d11e9de96dbc8f3ea6ec2e9444004796ed","C10"],["recvIa","cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_AUX_28I.txt","dade7b868d2a20020048a587162d9272b47f9b9a7b71fc7c653cc879a86ee30c","C11"],["w10j","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28j/HANDOFF_DENSE_28J.md","4db004e501a9a97c92c07a9cfda21bdd2cc35972f47d12ae4d1c6561c03df050","C12"],["w10ja","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28j/CLAIMS_HANDOFF_DENSE_28J.txt","931d65afbc531de2152c2abd4218c3a016d0de390355a68472401bb7ecad3ab0","C13"],["h28k","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28k/HANDOFF_DENSE_28K.md","05727901186fa8dc01e1be09109c0c6a5fa26fe77eff37793673b0b08d681dcb","C14"],["a28k","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28k/CLAIMS_HANDOFF_DENSE_28K.txt","c8d0d17adcde0e2ffb12907a1d0d4d979dd051796953fdf70f583f7dd8b2b552","C15"],["iC18","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_w10_index28/index10.py","242f0ecd16412a5dd5e3ae18aba413283dbb495d6913cb93b6f610b6ba4432a6","C16"],["iC16","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_W10_28h/route10.py","c5eebc09487dbfbea37bb8473b4559d1043c8d4d67edea7f0c4e43985bafe5f9","C17"],["iC17","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_ad2_pc28/ad2_join.py","739ae52ed738d84f5a3231ec5b1ee8feac35796f721293b6f3c3a1b1af0b464a","C18"],["iC41","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_28i/spend_i.py","a36d531ef16a46d79b6456e82a1329dc57b6511cf95de1f37cef5f9714cf77cf","C19"],["kC57","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28k/subset_k.py","b8ffc5c0d6f229cf1e998eac883dff98180d4de5d2a9900dab19cf5d882668c4","C20"],["ordI","cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_28I.md","545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7","C21"],["board","cl_mainline_coord_resume_20261226/takeover/AUX_BOARD_20261228_r11.html","42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42","C22"]]
uses=[["iC18",57,"x.startswith(\"toy:\")"],["iC18",94,"def match("],["iC17",9,"MODEL = \"toy:DenseTNT\""],["iC16",91,"ad.check_synthetic(c)"],["iC16",100,"found = ix.match("],["iC16",154,"toy:T3:release:"],["iC16",155,"toy:T3:access:"],["iC41",78,"reply=consume(request,route,emit)"],["iC41",103,"root.parent==MOCK"],["iC41",166,"_claim(folder)"],["iC41",192,"old.ToyT3().once("],["iC41",194,"_put(folder,'accepted',final)"],["iC41",199,"_put(folder,'hold'"],["kC57",88,"class Receiver:"],["kC57",95,"def __init__(self,source,wr,commit,beside):"],["kC57",98,"def __call__(self,request,route,emit):"],["kC57",101,"self.source(request,route)"],["kC57",108,"self.commit(request,route,result,emit)"],["w10j",11,"W10 的消费确认只载身份"],["h28k",28,"subset_k.Receiver"],["recvI",12,"W10 的排他接收、实退和异常留置已交"],["ordI",8,"W10 在现有内存消费端外"],["board",29,"W10\",\"DenseTNT\",\"T3 专用程序\""]]
texts={}
pins={}
for tag,relative,pin,cid in bind:
    p=T/relative
    check(cid+".path",p.resolve()==p,True)
    b=p.read_bytes()
    check(cid+".sha",sha(b),pin)
    pins[tag]=pin
    texts[tag]=b.decode("utf-8-sig").splitlines()
for i in (0,3,5,7,9,11,13):
    k=bind[i][0]
    ack=texts[bind[i+1][0]]
    check(k+".after",ack[1],"draft sha256 after fill: "+pins[k])
    check(k+".last",ack[-1],"RESULT: PASS")
for k,n,lit in uses:
    check(k+"."+str(n)+" "+lit,lit in texts[k][n-1],True)
for name in ("iC41","iC16","kC57"):
    check("28K bound "+name,any(s.endswith(" | "+pins[name]) for s in texts["h28k"]),True)
check("29Q7 literal W10 in orders",any("W10" in s for s in texts['order'][:9]),False)
check("ordinary files",len(bind),22)
check("named pointers",len(uses),23)
print("Static only. Existing evidence, no data, program execution, reapproval or field action.")
