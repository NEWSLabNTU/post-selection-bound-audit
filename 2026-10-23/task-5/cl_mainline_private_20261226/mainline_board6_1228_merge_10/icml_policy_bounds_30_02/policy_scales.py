"""Private, descriptive re-expression of pre-existing aggregate tables only."""
import hashlib,re,sys
from pathlib import Path
FILES = {
  "ms": [
    "cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md",
    "456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2"
  ],
  "cl259": [
    "cl259_direction_prior_selection_controls\\REPORT_CL259.md",
    "0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37"
  ],
  "former": [
    "cl_mainline_board6_20261225\\MAINLINE_BOARD_6_20261226_r5.md",
    "219ce4e0354e463863510de749b39f36405fb6e337ea385134a5a50d91468506"
  ],
  "visit1": [
    "cl182_seed1_scoring_store_b6\\REPORT_CL182.md",
    "9284754f3b6c3e3d210fd8224ce70e2701b0b709e143a8c8edcb313f71744b79"
  ],
  "visit2": [
    "cl152_seed2_oracle_descriptives\\REPORT_CL152.md",
    "dafd75a5535648be0eb5f9871ffb3fbb3d3c6e927de3e6db7add677fd2ceeebd"
  ],
  "visit3": [
    "cl167_seed3_scoring_and_descriptives\\REPORT_CL167.md",
    "206ef91b27ddb77fc5112517101221cedcf5990b01cf0a4b4fde56496b928e35"
  ],
  "s3": [
    "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md",
    "7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"
  ],
  "s4": [
    "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md",
    "35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a"
  ],
  "sdoc": [
    "cl_mainline_mtr_nuplan_heldout_20261225\\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md",
    "7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861"
  ],
  "sdocm": [
    "cl_mainline_mtr_nuplan_heldout_20261225\\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md",
    "44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5"
  ],
  "approved": [
    "cl_mainline_coord_resume_20261226\\takeover\\P06_F3_30N01_r2.md",
    "92ed724f88e97a1b11d28072514b8cbe5fffee9a001fa9eb16c6aa1e4d656ff5"
  ],
  "walk": [
    "cl1332_mtr_nuplan_118\\exec\\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
    "bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e"
  ]
}
def audit(k,x,y):
    print(k, 'observed', x, 'expected', y)
    if x != y: raise SystemExit(1)
def getdata():
    out={}
    for k,(f,h) in FILES.items():
        raw=Path(f).read_bytes()
        audit(k+' '+f,hashlib.sha256(raw).hexdigest(),h)
        out[k]=raw.decode('utf-8-sig').splitlines()
    return out
def nums(s):
    return [float(x) for x in re.findall(r'[-+]?\d+(?:\.\d+)?',s.replace('−','-'))]
def cell(k,r,j):
    return nums(data[k][r-1].strip().strip('|').split('|')[j])
def shown(arr,h):
    return ' '.join(f'{x*100/h:+.4f}' for x in arr)
print('From T5: python -IB -X utf8',sys.argv[0],sys.version)
data=getdata()
print('WOMD, own eligible windows. mm and percent of raw H. Bracket endpoints are rescaled for reference only, no ratio confidence interval.')
for i,(name,j) in enumerate(zip(['NDPNet','Wayformer','AutoBot','DenseTNT','MTR'],[1,2,3,5,6]),1):
    h=cell('ms',85,i)[0]
    a=cell('ms',123,j);b=cell('ms',124,j)
    print(name,'H',h, 'S-CG',a, 'scale',shown(a,h), 'S-N6',b, 'scale',shown(b,h))
print('AutoBot nuPlan dev. All windows. Three seeds, 40 equally weighted vehicle days.')
h3=[cell(k,r,1)[0] for k,r in [('visit1',84),('visit2',11),('visit3',81)]]
hd=sum(h3)/len(h3)
print('H per seed',h3,'H mean',hd)
for r in [209,188,196,197,198]:
    a=cell('cl259',r,1)
    print('CL259:'+str(r),a,'H scale reference only',shown(a,hd))
hw,hn=[cell('former',286,j)[0] for j in (3,5)]
print('AutoBot, all windows WOMD vs nuPlan test (not dev). Published weights, no refit. Ratios of means.')
print('WOMD H',hw,'nuPlan H',hn)
w,nu={},{}
for name,j in [('S-C',4),('N6-C',2),('S-N6',3)]:
    a,b=cell('ms',36,j),cell('ms',41,j)
    w[name]=a[0];nu[name]=b[0]
    print(name,'WOMD',a,'nuPlan',b,'mm shift',f'{b[0]-a[0]:+.3f}','scales',shown(a[:1],hw),shown(b[:1],hn),'pp shift',f'{100*(b[0]/hn-a[0]/hw):+.4f}')
    print('Outer endpoints only (not direct intervals), day/cluster vs WOMD:',[(round(b[i]-a[2],3),round(b[i+1]-a[1],3)) for i in (1,3)])
print('Heldout S-N6 / fixed H, day and cluster, rescaled endpoints',shown(cell('ms',41,3),hn))
for name,vals in [('W',w),('N',nu)]:
    audit(name+' identity at published precision',round(vals['S-C']-vals['N6-C'],3),vals['S-N6'])
print('Decomposition of the all-window signed contrast. Delta of numerator at fixed WOMD H, then replace H, pp')
p=100*(nu['S-N6']-w['S-N6'])/hw
q=100*nu['S-N6']*(1/hn-1/hw)
print(p,q,p+q)
print('Opposite order of substitution, pp (numerator component, H component)')
print(100*(nu['S-N6']-w['S-N6'])/hn,100*w['S-N6']*(1/hn-1/hw))
print('WOMD all-window reference values for cross-domain questions: S-C, N6-C, S-N6, S-CG, H (mm), two scales in %')
for name,r,j,k in [('Wayformer',37,2,2),('MTR',40,4,None)]:
    t=cell('ms',r,4)[0];n=cell('ms',r,2)[0];d=cell('ms',r,3)[0];g=cell('ms',162,j)[0]
    h=cell('former',286,k)[0] if k else cell('ms',85,5)[0]*3247/5858
    print(name,t,n,d,g,h,shown([d,g],h))
print('No windows, labels, simulations, bootstrap reruns or revised acceptance criteria.')
