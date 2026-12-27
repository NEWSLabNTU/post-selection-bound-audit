"""Cross-check the supplied note against pre-existing text and displayed tables only."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone,timedelta
from decimal import Decimal as D
import sys, re, json
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise SystemExit(1)
def h(b):return sha256(b).hexdigest()
check('before',h(Path(__file__).read_bytes()),sys.argv[1])
pins={"C600":["cl_mainline_threeway_20261226\\NOTE_TO_COORDINATOR_MTR_SPEED_SEGMENTS_20261227.md","669e149db333ed828645131323c3c5a42ac302526b03716ac6144d6213c15e3d"],"C601":["cl_mainline_threeway_20261226\\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md","ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62"],"C602":["cl_mainline_private_20261226\\ROUTE_AND_SPEED_20261226.md","9017e11b90a6eeb7fb8d5ef0b1e404c081a43455b53376532bd8d2c5d219e47c"],"C605":["cl_mainline_threeway_20261226\\JUDGEMENT_CODEX_RULING_ACL_ROUTE_SPEED_20261226.md","30a3f3e1527f4b30f1d39a9911660ac062d18593d1c537671b73c09ffdb47414"],"C607":["cl_mainline_coord_resume_20261226\\takeover\\MTR_WOMD_FALLBACK_POSTJOINT_20261226.md","363ac32fc9fd6922e6a0ed04ac8b82e8d03537db41c894012b71a514e98e0173"],"C610":["cl1329_keyan11\\b2_1226\\deliv3\\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"],"C614":["cl_mainline_threeway_20261226\\CLAIMS_NOTE_TO_COORDINATOR_MTR_SPEED_SEGMENTS_20261227.txt","2b16b7e014794c80b3b5a586eeed176517ec5ff356311b4daebd9fb5772d49fa"],"C615":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_SEGMENTS_20261227.json","ae055be8b06688021fd719d229c3c3d81ea575b95c64f3f710a146122b808d85"],"C617":["cl_mainline_coord_resume_20261226\\takeover\\POSTJOINT_REVIEW_20261227.md","d7c33cd5f6a7491536091bba7ddad08af61aebcd72d150ae5121b677d8a37745"],"C618":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_POSTJOINT_REVIEW_20261227.txt","fe7abd399581a34e54274bae1a5083a4a80bc8100151cacdc4caa98fff1f573b"],"C11":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_WOMD_AFTER06_20261226.md","106d0ae25416dd3a3ce7a769106cc55a855f3882c206e983d05ace30594112ff"],"C28":["cl_mainline_coord_resume_20261226\\takeover\\MTR_WOMD_FALLBACK_POSTJOINT_20261226_r2.md","afb6f0f802b2535aaad7eee2654c17f424d8e5b0c759f48ca7c4426d015e535c"],"C620":["cl_mainline_coord_resume_20261226\\takeover\\SUPP_SPEED_SEGMENTS_PC_20261227.md","32a4361c6470d766d3793fc7a824867101ce9e1be954a436bdd3bdfe79c57a0f"],"C621":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_SUPP_SPEED_SEGMENTS_PC_20261227.txt","79f324344e42fc026d37233f29048fa83f9ccb0e3e8b09efe05107267fc5e471"],"C622":["cl_mainline_private_20261226\\CLAIMS_ROUTE_AND_SPEED_20261226.txt","75e3483ec730b48cb50a53f02a7002e7090b0cdc925594f45826f1cd92d38510"],"C623":["cl_mainline_threeway_20261226\\CLAIMS_JUDGEMENT_CODEX_RULING_ACL_ROUTE_SPEED_20261226.txt","b1e1241ffd78918c89e9582823192532c222e079d16e70a1d4f8c3e140e7a3a8"],"C624":["cl1329_keyan11\\b2_1226\\deliv3\\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt","ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3"]}
raw={}
for k,(p,d) in pins.items():
    data=Path(p).read_bytes()
    check(k,h(data),d)
    raw[k]=data.decode('utf-8-sig').splitlines()
for k,r in [('C600','C614'),('C602','C622'),('C605','C623'),('C610','C624'),('C617','C618'),('C620','C621')]:
    check('receipt '+r,raw[r][-1],'RESULT: PASS')
    check('received '+r,raw[r][1],'draft sha256 after fill: '+pins[k][1])
m=json.loads('\n'.join(raw['C615']))['original']
check('owner',m['type'],'userMessage')
check('owner text',m['content'][0]['text'].splitlines(),[str(Path(pins['C600'][0]).resolve()),pins['C600'][1]])
by_path={v[0]:k for k,v in pins.items()}
n=0
for row in raw['C600']:
    if not re.match(r'^C\d+ \| ',row):continue
    tag,kind,path,*meta=row.split(' | ')
    k=by_path[path[3:]]
    if kind=='sha':
        check(tag+' hash',pins[k][1],meta[0])
    elif kind=='line':
        i=int(meta[0]);wanted=json.loads(meta[1][len('contains '):])
        check(tag+' '+k+' line '+str(i)+' includes '+wanted,wanted in raw[k][i-1],True)
    else:raise SystemExit('kind')
    n+=1
check('citations',n,13)
tz=timezone(timedelta(hours=8))
for k,hm in [('C602','14:32'),('C605','14:48')]:
    tm=datetime.fromtimestamp(Path(pins[k][0]).stat().st_mtime,tz)
    print(k,'local evidence only',tm.isoformat())
    check(k+' Taipei mtime',tm.strftime('%Y-%m-%d %H:%M'),'2026-12-26 '+hm)
check('contemporaneous reference',pins['C602'][1] in raw['C605'][99],True)
check('original prespec covers groups', '中段与高段' in raw['C601'][20],True)
check('original prespec line numbered edges',bool(re.search(r'v[3679]',raw['C601'][20])),False)
check('separate accepted witness', '06 在 20:32:27 首次开标签' in raw['C11'][8],True)
def parts(k,i):return [s.strip() for s in raw[k][i-1].strip('|').split('|')]
for model,cut_i,base,report in [('AutoBot',113,140,16),('NDPNet',108,125,19)]:
    q=[]
    for f in range(5):
        r=parts('C610',cut_i+f)
        check('fold',r[:2],[model,str(f)])
        cuts=list(map(D,r[3].split(',')))
        check('deciles',len(cuts),9)
        q.append(cuts[6])
    print('seventh from printed table',model,q,min(q),max(q))
    z=[parts('C610',base+i) for i in range(10)]
    check(model+' order',[r[0] for r in z],['v'+str(i) for i in range(10)])
    N=sum(int(r[1]) for r in z)
    check(model+' n',N,5858)
    for i,(a,b) in enumerate([(0,3),(3,7),(7,10)]):
        ref=parts('C602',report+i)
        check(model+' strata', ref[:2],[model,'v%d–v%d'%(a,b-1)])
        check(model+' support',sum(int(r[1]) for r in z[a:b]),int(ref[2].replace(',','')))
        signed=sum(int(r[1])*D(r[9].split()[0]) for r in z[a:b])
        check(model+' printed contribution '+ref[1],(signed/N).quantize(D('.001')),D(ref[5].replace('−','-')))
check('after',h(Path(__file__).read_bytes()),sys.argv[1])
print('PASS document timing and rounded legacy contributions only; no MTR speed or measured response')
