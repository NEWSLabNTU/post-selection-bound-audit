import json,csv,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parent
E=T/'cl829_mtr_formal_training_entry/exec'
def checked(p,h):
 b=p.read_bytes()
 assert hashlib.sha256(b).hexdigest()==h
 return b.decode('utf-8-sig')
cert=list(csv.DictReader(checked(E/'cl1118_inputs/M0_CERTIFICATE_DIGESTS_20261213.tsv','4cc26e17f05e278cd84d3be5fb837e4b959b975bcdaad06d65dd8ec2a292c4c7').splitlines(),delimiter='\t'))
formal=list(csv.DictReader(checked(E/'mtr_133_gap_20261211/reserve_cl1067/MTR_WOMD_FORMAL_LEDGERS_20261213.tsv','c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506').splitlines(),delimiter='\t'))
for r in formal:
 s=r['seed'][-2:]
 nms=['LEDGER.jsonl','READBACK.json','HEADER.json','RUN_IDENTITY.json']
 main={'root':r['folder'],'pins':{n:r[n+'_sha256'] for n in nms}}
 if s!='08':
    rows=[t for t in cert if t['seed']==s]
    other={'root':rows[0]['folder'],'pins':{a['file']:a['sha256'] for a in rows if a['file'] in nms+['MERGE.json']}}
 else:
    lines=checked(E/'cl1138_gpu1/records/ssh139_07_cert08.txt','b58b942ab939c00863fe01ed8567847cb572a543217124a7dfc11ac3c43c670e').splitlines()[:11]
    other={'root':str(Path(r['folder']).parent/'certificate').replace('\\','/'),'pins':{l.split()[1]:l.split()[2] for l in lines if l.startswith('SHA ')}}
 assert set(other['pins'])>=set(nms)
 data=dict(s=s,host=r['host'],ck=r['checkpoint_sha256'],formal=main,certificate=other)
 with (D/('roots'+s+'.json')).open('xb') as f:f.write((json.dumps(data,sort_keys=True)+'\n').encode())
