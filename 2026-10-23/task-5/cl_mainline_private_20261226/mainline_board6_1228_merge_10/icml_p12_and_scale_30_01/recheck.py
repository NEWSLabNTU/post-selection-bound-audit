"""Private re-expression of published aggregates. No individual records, no draws."""
import sys,re
from pathlib import Path
from hashlib import sha256
from decimal import Decimal as D
print('Python',sys.version, 'stdlib only. Invocation from T5: python -IB -X utf8',sys.argv[0])
def check(k,obs,exp):
    print(k,'observed',obs,'expected',exp)
    if obs != exp: raise ValueError(k)
def read(f,h):
    b=Path(f).read_bytes()
    check(f,sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
board=read(r"cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md","456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2")
old=read(r"cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md","219ce4e0354e463863510de749b39f36405fb6e337ea385134a5a50d91468506")
def row(src,k,name):
    t=[v.strip().replace('−','-') for v in src[k-1].strip('|').split('|')]
    check('row '+str(k),t[0],name)
    return t
def num(s):return D(s.split()[0])
def pts(k,name):
    r=row(board,k,name)
    n,d,s=map(num,r[2:5])
    check(name+' W1-W4 vs W2',s-n,d)
    return s,n,d
a,w,m,u=pts(36,'AutoBot WOMD'),pts(37,'Wayformer WOMD'),pts(40,'**MTR WOMD**'),pts(41,'AutoBot nuPlan 留出')
ba=num(row(board,72,'AutoBot')[1])
bu=num(row(old,282,'B，校准比原生')[5])
ha=num(row(board,323,'AutoBot')[1])
hw=num(row(board,324,'Wayformer')[1])
hu=num(row(old,286,'事后上界')[5])
hm=D(re.search(r'为 ([0-9.]+) mm',board[330]).group(1))
for k,i,key in [(283,1,'W4'),(284,2,'W2'),(285,0,'W1')]:
    check('nuPlan/origin',num(row(old,k,key)[5]),u[i])
for x,b,h,expect in [(a,ba,ha,('30.8','29.2')),(u,bu,hu,('32.0','26.1'))]:
    print('B,S-C,N-C,W2,H in mm',b,*x,h)
    v=[100*z/h for z in (b,x[0],x[1],b+x[0],b+x[1],x[2])]
    print('B/H, S-C/H, N-C/H, S-native/H, N-native/H, W2/H in %:',*[f'{p:.6f}' for p in v])
    check('reported native, rounded 0.1%',tuple(f'{p:.1f}' for p in v[3:5]),expect)
def quantities(x,b):return b,x[0],x[1],x[0]+b,x[1]+b,x[2]
for method in ('difference mm','normalized points'):
    diff=[(x-y if method=='difference mm' else 100*(x/hu-y/ha)) for x,y in zip(quantities(u,bu),quantities(a,ba))]
    print('nuPlan-heldout minus WOMD',method, 'calibration, S vs C, N vs C, S vs native, N vs native, W2: ',*[f'{p:.6f}' for p in diff])
    for q in (1,3):check('gap independent of common accounting baseline',abs(diff[q]-diff[q+1]-diff[5])<D('1e-20'),True)
for k,x,h in [('Wayformer',w,hw),('MTR',m,hm)]:
    print(k,'W2 mm',x[2],'H mm',h,'WOMD reference %',f'{100*x[2]/h:.6f}')
print('P12 arithmetic only. Timings below supplied by the user, not a host benchmark.')
print('256/128 time ratio greater than',D(420)/D('118.6'))
for n in (1,12):
    print('assuming linear projection from 128 to 1000 and identical blocks',n,'one world one core days',D('118.6')*1000/128*2000*n/86400)
print('1000 windows x 1 block x 2000, one user-measured operation, serial hours at 1.09',D("1.09")*2000/3600)
print('0.59 per draw x 2000, all blocks assumed included as in supplement, serial minutes',D('0.59')*2000/60)
print('No sample sizes assumed for actual jobs. No ETA, significance, fit or new result.')
print('RESULT: PASS')
