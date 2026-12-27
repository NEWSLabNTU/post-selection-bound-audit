from doc28 import *
D=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
H=D/'cl1328_dense'
J=D/'cl1327_dense'
MC=T/'cl829_mtr_formal_training_entry/exec'
M=MC/'cl1328_mt'
S=B/'dense'
P=T/'cl1324_keyan10/dense/numeric_a02_r2'
U=T/'cl1314_wfo/entry'
def leaf(n):
 f,=P.rglob(n+'.py')
 return f
links=dict(OWNER=B/'OWNER_WF28.txt',REQ=B/'REQUEST_WF_CL1328_r2.md',DI2=R/'delta_r2.diff',FZ=R/'freeze28.json',TS=R/'timestamp28.json',FR=L/'freeze28.py',SC=T/'cl1311_keyan10/FREEZE_WF_CL1311.md',GR=L/'grantreview.txt',POS=T/'cl1313_keyan10/WF-PC-CL1313-a01/result.json',ISSUE=L/'issue28.py',EAR=L/'outerreview.txt',RV2=L/'boundreview.txt',PARENT=U/'parent.py',ORD=U/'wayformer/order.py',FF=U/'F.json',C1=L/'cost28.py',C2=L/'cost_full.py',C3=L/'extra28.py',C4=L/'more.txt',TRAIN=H/'train28.txt',TRC=H/'train28.py',MAIN=H/'compare28.txt',MCODE=H/'compare28.py',SIM=S/'measure28.txt',SIMD=S/'menu28.c',SIMT=S/'test28.py',SIMR=L/'menucheck.txt',FIT=leaf('cl298_core'),POL=leaf('policies'),XY=J/'refit_xy/compare_xy27_01.txt',XYC=J/'refit_xy/compare_xy27.py',PART=H/'partial28_r2.txt',PARTC=H/'partial28_r2.py',ERR=H/'partial28.txt',TAP=J/'timing27_01.txt',TAPC=J/'timing27.py',IN=S/'input28.txt',INC=S/'input28.py',RD=leaf('reader_r2'),MA=leaf('main_candidate_CL1318'),COL=S/'columns28.txt',COLC=S/'columns28.py',MT1=M/'cost01.txt',MT2=M/'cost02.txt',MB=M/'bench.py',MJ=M/'joint28.py',HP=L/'hpclose.txt',MS=L/'mtstatus.txt',MH=MC/'cl1312_139/c1312018_139.out',MC=MC/'cl1311_mtr139_r2/collect07c1312018.out',OBS=T/'cl_mainline_review_1318_20261217/OBS_CL1318.txt',TR=L/'terminalreview.txt',RECV=R/'receive28.sh')
for n in [9756,9757,9766,9767,9768,9769,9770,9771,9772]:
 authenticated(n)
 links['H'+str(n%100)]=log(n)
 links['X'+str(n%100)]=log(n,'meta.json')
body=change(t(L/'body28.txt'),'18:58:25 前的具体冻结时点为 17:58:25','17:58:25')
for k,f in links.items():assert f.is_file(),k
dt='17:54:05，#9768 实见原进程 531296 在算，常驻 16.842 GiB，累计峰值 19.666 GiB，未释放。初始化 I＝615.419642186 秒。缓存后 22,344.284 秒为观测间隔，尚无完整首组 G、预算决定或退出回执。按 ceil(I＋133.5G)＋7,200≤172,800，G 至多 1,235.84 秒，另核实耗、剩余、有效期及资源。full107 继续，stop 只认计时，不认证正控或开放 T1。{H68 X68 Q16 Q17}'
def deliver(name,head,wf,dt=dt,more=None):
 doc(name,body.replace('@HEAD@',head).replace('@WF@',wf).replace('@DT@',dt),dict(links,**(more or {})))
