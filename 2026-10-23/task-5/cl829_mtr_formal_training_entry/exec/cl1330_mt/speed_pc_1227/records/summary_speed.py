from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

# Compare only new, already produced files. Do not execute the candidates.
named={"C602":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\records\\step0_speed.py","967d75969773b53050c0f43a230a5856a35e050c5ae94c2fbf72e6a0268dd446"],"C603":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\records\\step0_speed.txt","f02a500f61406e4a11c233c6b1db76f799295f1b778e0bf14fb18320359bcd95"],"C604":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\records\\speed_sources.py","84c0c105b264f7f9e44a69aad1c28e9aa308c2694a7ec048bc05111163a6e331"],"C605":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\records\\speed_sources.txt","302c6c6f68503dfd5ae1420321604e61ffaed17f74f9a23b2a482465ef5228cf"],"C606":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\speed27.py","40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0"],"C620":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\records\\step0_segments.py","01cff8035cc099d218befcb975ff06fde7b4d5b11b65f59a91ce617c16215d3b"],"C621":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\records\\step0_segments.txt","ebe90024f4aa24a57fec40be095e705810001108860f89298ab4004c795ec257"],"C607":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\records\\check_speed.py","3b7fc7169f2c43937956f0815574abb0d8370edd95d8853fa42cf61dcd80e88f"],"C608":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\records\\doc_speed.py","47da9d9a30a19679395318cd636ca4eb900db9e787664ce94542b84c6fe19d9c"],"C609":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\PLAN_SPEED_PC.md","05b5c476a2b015b3d6e2ee2acb56698796d0ea5e225e7bfb0d6ae869e1b599bb"],"C610":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\CLAIMS_PLAN_SPEED_PC.txt","ac25e92b2942e4d26cf844b90f56176a2459b0f0c149bb7d18e8ae1df5a7e24c"],"C611":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\records\\check_speed.txt","254321b10bd096ebb5bd59947af014a34230f7b7d3d76e8b202e26be6a0ca519"],"C612":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\records\\doc_speed_PLAN_SPEED_PC.txt","89a92ed55361dca3ad096cbb4a29ac8ac100bf81e9ab51bf45eb3ea02c6e60be"],"C622":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\records\\note27.py","ae6bd44dc9a6844cb553b2138eb7841ab8b5cece045b6b7aad0245679216e661"],"C623":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\records\\note27.txt","39820a43bed83eb31375c936fff36f32b0e2e5be9fc37dbf03a26470eb067817"],"C624":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\segments.py","2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09"],"C625":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\records\\check_segments.py","7851b4c89a54abf1e054a1d8b4bcfe667e29647ad5b77b93fb5fff2ce61a166f"],"C626":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\records\\doc_speed.py","40cb7207146e9b83cf6b318f33f3cc1b9378ade7f757ab1d2ae4cb5c034ba30f"],"C627":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\PLAN_SEGMENTS_PC.md","ea29c2925bb4104e7fdcb080ef8bbc872a7a721be540b4e868093dcdef7aa3ce"],"C628":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\CLAIMS_PLAN_SEGMENTS_PC.txt","fc5d83608d4536ca2ae1409ddf71e9c63513ed112c18d03999d0f14088602f17"],"C629":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\records\\check_segments.txt","9f4a5d41b83f6ef431cff0dd01e6cc334d380b7baae82fc32cc09e30a684f0d7"],"C630":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\records\\doc_speed_PLAN_SEGMENTS_PC.txt","8bb28bd6d914c33eda50fca5e2f029672b2aa738da6933fa96f92df8fe4c3f98"]}
for k,(p,h) in named.items():
    b=(root/p).read_bytes()
    ck(k+' '+p,sha(b),h)
    if k in ('C611','C629'):
        lines=b.decode('utf8').splitlines()
        ck(k+' terminal',lines[-1],'RESULT: PASS')
        flags=[i for i,x in enumerate(lines,1) if x.startswith('negative ')]
        say('total / observed-expected lines / tagged counterexamples',k,len(lines),sum(' observed ' in x and ' expected ' in x for x in lines),len(flags))
        for i in flags:say(k,i,lines[i-1])
    if k in ('C606','C607','C624','C625'):
        for i,v in enumerate(b.decode('utf8').splitlines(),1):
            if re.match(r'^(    )?(def |class )',v):say('locate',k,i,v)
say('new items compared',len(named))
n=5858
say('planning per original count N',n,'read-only keyless vectors v, f, own',17*n,
    'per history numerical field bytes',9,'one pass decoding numeric bytes',9*n,
    'additional whole-array payload if expanded (comparison only)',32*21*(39*4+1),
    'matrix bytes shared',20000*n*2,'kernel 500 rows float64 bytes',500*n*8,
    '17 approved vectors per seed, three seeds',17*3*8*n,'extra two index/count blocks 100 windows-batches',2*100*n*8,
    'five folds x nine float64 cuts',5*9*8)
say('No observed high-water, duration, real archive sizes or host forecast.')
ck('after',sha(src.read_bytes()),sys.argv[1])
