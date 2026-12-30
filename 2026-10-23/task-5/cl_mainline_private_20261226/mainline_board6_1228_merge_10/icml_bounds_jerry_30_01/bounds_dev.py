import hashlib,re,sys
from pathlib import Path
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def test(x,actual,expected):
    print(x, 'observed',actual,'expected',expected)
    if actual!=expected: raise SystemExit(1)
files={"report":["cl290_own_swap_override\\part0\\REPORT_CL290_PART0.md","ab280feb7b33d7e7ea4dc9cd8fcf64e3814ab03b997899ff6f6372746a20cefa"],"s":["cl290_own_swap_override\\part0\\PART0_SUMMARY.json","f24a1bfdc7b74146d27700b61cdb9e84b74ff947539396e9e3db071768a53831"],"dev":["cl259_direction_prior_selection_controls\\REPORT_CL259.md","0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37"],"master":["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md","456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2"],"supp":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],"walk":["cl1332_mtr_nuplan_118\\exec\\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md","7adefbf80f80fe0c14a836c785dda13177f34f435b7189b5ac3ed7bde4008ac4"]}
import math, json
print('Reproduction: python -IB -X utf8',sys.argv[0],sys.version)
def filelines(n):
    path,h=files[n]
    test(n+' digest',sha(path),h)
    return Path(path).read_text('utf-8-sig').splitlines()
def row(lines,i):
    return [x.strip() for x in lines[i-1].strip().strip('|').split('|')]
def num(cell):return float(re.search(r'[-+]?\d+(?:\.\d+)?',cell.replace('−','-')).group(0))
master=filelines('master')
dev=filelines('dev')
report=filelines('report')
agg=json.loads('\n'.join(filelines('s')))
print('Existing descriptive development aggregates, all windows, 40 equally weighted vehicle-days.')
test('dev windows / recordings', (agg['n_windows'],agg['n_recordings']),(2915,146))
for col,tag in enumerate(['A','B'],2):
    obj=agg['objects'][tag]
    days=obj['d_i']; n=len(days)
    test('days',n,40)
    test('max discrepancy of day means vs 40 printed, at most 0.00000051 mm',max(abs(x-float(row(report,59+j)[col])) for j,x in enumerate(days))<=.00000051,True)
    val=sorted(days,reverse=True); total=math.fsum(val); m=total/n
    test('positive days',sum(x>0 for x in days),int(row(report,39)[1+(col-2)*3]))
    test('mean at printed precision',round(m,6),float(row(report,49)[col-1]))
    m38=math.fsum(val[2:])/(n-2)
    test('38-day mean',round(m38,6),float(row(report,50)[col-1]))
    print(tag,obj['definition'],'trimmed mean ratio',m38/m,'retained sum ratio',math.fsum(val[2:])/total)
    # Bound on arbitrary removal of k observed days, keeping fitted arms fixed. No new cutoff or CI.
    k=next(j for j in range(n+1) if math.fsum(val[j:])<=0)
    print('minimum count neutralizable to erase signed net',k,'fixed-denominator residuals at k-1,k',math.fsum(val[k-1:])/n,math.fsum(val[k:])/n)
    if tag=='A':
        print('relative mean retained after neutralising 67 largest contributions, not 67 days',num(row(report,45)[1])/m)
s_cg,n_cg,s_n=[num(row(dev,j)[1]) for j in (209,196,188)]
test('S-CG = S-N6 + N6-CG, as printed',round(n_cg+s_n,3),s_cg)
test('CL259 vs CL290 B',round(m,3),s_n)
print('N6 difference / S-CG (ratio of printed development estimates)',n_cg/s_cg)
print('All percentages below use native H as a unit of scale only, distinct from calibrated H_C')
for label,j,k in [('NDPNet',1,1),('Wayformer',2,2),('AutoBot',3,3),('MTR',5,6)]:
    H=num(row(master,85)[j]);S=num(row(master,117)[k]);CG=num(row(master,118)[k]);diff=num(row(master,123)[k])
    print(label,'eligible H, printed S/H, CG/H, paired difference/H in %',H,100*S/H,100*CG/H,100*diff/H)
    test(label+' printed S,H',round(100*S/H,1),num(row(master,92)[j]))
    test(label+' printed CG,H',round(100*CG/H,1),num(row(master,94)[j]))
print('Mathematical example already in supplement 03 r16 properties 25/29, no simulated datasets.')
sup=filelines('supp')
test('signed example',all(s in sup[311] for s in ['(2, 1)','(0, 1)','(0, 0.5)']),True)
# Allowed shifts (a,0),(a+2b,0) with b >=0. Feasible a=1,b=0. z=(+1,1),(-1,1) divided by sqrt(2).
a=1/math.sqrt(2)
primal=math.hypot(1,1)
dual=(3*a+a)/2
print('primal, dual, k inner products with z',primal,dual,0,-a)
test('objective gap < 1e-14',abs(primal-dual)<1.e-14,True)
V=math.hypot(1,.5)
R=primal-V
A=.5*a
B=.5**2/(2*primal)
d=.5
print('geometry lower, certified point interval, aim, action distance, aim minus R',A-B,[dual-V,primal-V],A,d,A-R)
test('chain at printed precision',all(f'{x:.5f}' in sup[315] for x in [R,A,d]),True)
# Check only the certificate-ledger component. No extra predictions of the actual date.
walk=filelines('walk')
l,h=map(float,re.findall(r'\d+\.\d+',row(walk,150)[2]))
print('certificate hours extrapolated in 12/25 walk single, perfect balance, 2+1 equal whole seed jobs on two cards')
for f in (1,.5,2/3): print(l*f,h*f)
print('No private per-window data, held-out inputs, labels or live execution.')
