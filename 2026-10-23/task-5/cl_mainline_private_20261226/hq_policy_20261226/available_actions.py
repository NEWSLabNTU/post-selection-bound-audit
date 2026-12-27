from pathlib import Path
from statistics import mean
import csv,sys,json,hashlib
P={"cl182":["cl182_seed1_scoring_store_b6/REPORT_CL182.md","9284754f3b6c3e3d210fd8224ce70e2701b0b709e143a8c8edcb313f71744b79"],"cl152":["cl152_seed2_oracle_descriptives/REPORT_CL152.md","dafd75a5535648be0eb5f9871ffb3fbb3d3c6e927de3e6db7add677fd2ceeebd"],"cl167":["cl167_seed3_scoring_and_descriptives/REPORT_CL167.md","206ef91b27ddb77fc5112517101221cedcf5990b01cf0a4b4fde56496b928e35"],"r900":["cl900_excess_over_displacement_bands/exec/REPORT_CL900.md","58b619ed131b6f9065bfb51837f5f5dcca6cccf63492c91f3ee317b32100332f"],"c891json":["cl891_gain_by_flip_cell/exec/RESULTS_CL891.json","5e5639ec78d06b3e4bfbed3e45ddb5bc8d867f0aebcb93cf81ce59464a9afa0a"],"z900":["cl900_excess_over_displacement_bands/exec/RESULTS_CL900.json","964f38de99f92ded95f75e06a20abc04fa6bc73b4616a5119b1dde221155cff8"],"hh0":["cl182_seed1_scoring_store_b6/results/desc_fetch/desc/out/T1_B1.csv","943cc123af36976213473b165d41212ca613e4793c9865a76fabf7eb91209a49"],"hh1":["cl152_seed2_oracle_descriptives/results/out/T1_B1.csv","f2b12f726994726ad575fd245d76448580b3fb3e40bc8b39d0e5c99f58bc1f67"],"hh2":["cl167_seed3_scoring_and_descriptives/results/out/T1_B1.csv","630c9a2cd42f1eaded9074ee0eae0b0620196cfaca854927b21c116856473f8e"],"bb0":["cl182_seed1_scoring_store_b6/results/desc_fetch/desc/out/T3_B4.csv","3281604f5025d7f3c378324590df27f78e0b93957c66dc36a5d50d53321a4f6e"],"bb1":["cl152_seed2_oracle_descriptives/results/out/T3_B4.csv","5d5bcdf5faf19253992dc5eb08a00feb73c00d2e180d251db59e8f5c00e47649"],"bb2":["cl167_seed3_scoring_and_descriptives/results/out/T3_B4.csv","4794805efe76597fcdf88daf43bfa61e0cdb6c967de7b41f848e00382e6a7615"]}
print(sys.version,'stdlib. mm. Recombine published aggregates only.')
def check(msg,x,y):
    print('check',msg,'observed',x,'expected',y)
    if x!=y:raise ValueError(msg)
for k,(p,h) in P.items():check(k,hashlib.sha256(Path(p).read_bytes()).hexdigest(),h)
def read(k):return Path(P[k][0]).read_text(encoding='utf-8-sig')
def lines(k,n):return read(k).splitlines()[n-1]
for k,n in [('cl182',60),('cl152',138),('cl167',75)]:
    line=lines(k,n)
    print(k,n,line)
    check('eligible',('2,455' in line and 'L_w' in line),True)
c,d=[json.loads(read(k))['systems'] for k in ('c891json','z900')]
both=[[],[],[]]
for pol,number in [('S-PI-med',0),('S-PI-mean',1)]:
    data=[]
    for i in range(3):
        key=str(20261006+i)
        src=lines('r900',56+2*i+number).strip('| ').split('|')
        total=sum(cell['n'] for cell in c[key][pol]['cells'].values())
        check('seed policy exceptions n',tuple(q.strip() for q in src),(key,pol,'0',str(total)))
        H=float(list(csv.DictReader(read('hh'+str(i)).splitlines()))[0]['value'])
        b4=list(csv.DictReader(read('bb'+str(i)).splitlines()))
        W=H*float(b4[5]['value'])
        Hs=float(b4[6]['value'])
        geom=d[key][pol]['11']
        D=geom['acted_displacement_mass_mm'];U=geom['acted_U_mm']
        cap=(D+U+1e-6)/2
        both[i].append(cap)
        data.append((H,W,Hs,cap,H-cap,Hs-cap,H-W-cap,(H-W-cap)/(H-U),(H-cap)/(H-U)))
        print('support',pol,key,'not acted out of 2455 eligible',2455-total)
    print(pol,'H W Hs vetoUB full_gap_LB Hs_minus_vetoUB unchanged_winner_gap_LB unchanged_vs_orig full_leftShare')
    for key,row in zip(('06','07','08','seed_mean'),data+[list(map(mean,zip(*data)))]):print('bound',key,*row)
    if number==1:
        print('two fixed proposals and abstention hindsight, full residual LB 06 07 08',[row[0]-sum(cc) for row,cc in zip(data,both)])
print('Synthetic proof, arbitrary mm. q0=0, changed winner=1, native ADE=10. Rows = (key, changed, reported ADE, original query edited ADE)')
out=[]
for inactive in (7,2):
    rows=[('abstain',0,10,10),('stay',0,5,5),('h',1,3,6),('g',1,4,5),('loser',1,9,inactive)]
    h=max(rows,key=lambda t:10-t[2]);g=rows[3]
    H=10-h[2];Hs=max(10-r[2] for r in rows if not r[1]);HQ=max(10-r[3] for r in rows)
    G=10-g[2];Mg=10-g[3];Kg=g[3]-g[2];Kh=h[3]-h[2]
    panels=[(r[0],r[1],10-r[2],10-r[3],r[3]-r[2]) for r in [h,g]]
    out.append((panels,Hs))
    val=H-G-(HQ-Mg);upper=min(Kh,H-Hs,H-Mg)-Kg
    print('synthetic',rows,'panels',panels,'Hs',Hs,'HQ',HQ,'target',val,'upper',upper)
    check('identity',val,H-HQ-Kg)
    check('upper',val<=upper,True)
    check('sign example',val,1 if inactive==7 else -2)
check('same two panels and Hsame',out[0],out[1])
print('RESULT: PASS')