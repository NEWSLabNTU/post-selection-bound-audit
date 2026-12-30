"""Executable acceptance. Use python -IB -X utf8 check_join3.py. No command line data."""
import sys
from pathlib import Path
import json
import math
from decimal import Decimal, localcontext
import numpy as np
import scipy

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import join3 as j
sys.path.pop(0)
S = j.SYSTEMS
F = "formal/20261006/0/"
C = "certificate/20261006/0/"
def check(name, observed, expected):
    print(name, "observed", observed, "expected", expected, flush=True)
    if observed != expected:
        raise AssertionError(name)

def must_reject(name, f, typ):
    try:
        f()
    except typ as e:
        check(name,type(e).__name__,typ.__name__)
        return
    raise AssertionError(name + " accepted")

def xy(x):
    v=np.zeros((30,2),dtype=np.float64)
    v[:,0]=x
    return v

def predict(i, n, cert):
    raw=(1.,-2.,2.,4.)[i]
    t=np.zeros((n,64,30,2),dtype=np.float32)
    t[:,:,:,0]=3
    t[0,:,:,0]=6
    t[0,0,:,0]=raw
    t[0,4,:,0]=raw+.125 if cert else 3
    t[0,7,:,0]=5
    t[0,6,:,0]=4
    t[0,63,:,0]=5
    t[0,[8,11],:,0]=2
    t[1,0]=[1,1]
    p=np.zeros((n,64),dtype=np.float32)
    p[:,0]=1
    p[0,[0,4,63,7]]=.25
    p[0,6]=2**-24
    if cert:
        p[0,0],p[0,4]=0,.5
    kept=np.tile(np.arange(6,dtype=np.int64),(n,1))
    kept[0]=[4,11,7,8,12,13]
    if n>32:
        t[32,3,:,0]=.125 if cert else 0
        t[32,63,:,0]=4
        t[32,4,:,0]=5
        t[33,0,:,0]=2
        t[34,0,:,0]=1.5
        p[32,0],p[32,3],p[32,63]=0,.75,.25
        kept[32]=[4,3,1,2,0,6]
    pred=j.ledger.Prediction((t,p,np.argmax(p,axis=1)))
    pred.kept=kept
    pred.synthetic_kept_traj=t[np.arange(n)[:,None],kept].copy()
    return pred

def fixture():
    windows,metas=[],[]
    for i in range(4):
        rec=f"SYNTH-{i}"
        key=dict(recording_id=rec,anchor_us=i,center_id="ego")
        wid=j.storage.digest(j.storage.canonical(key))
        windows.append(dict(window_id=wid,recording=rec,vehicle_day=rec,vehicle="vehicle"+str(i),
                            label_key=f"{rec}|{i}|ego",city="boston",date=str(i)))
        slots=["ego"]+[f"agent{k}" for k in range(1,32)]
        candidates=["outside"] if i!=3 else []
        acts=j.ledger.action_rows(slots,candidates)
        metas.append(dict(key=key,window_id=wid,vehicle_day=rec,slot_ids=slots,candidate_ids=candidates,
                          actions=acts,pos=i,input_sha256=[j.digest(j.encoded([wid,a])) for a in acts]))
    systems,books={},{}
    for pack in j.PACKINGS:
        books[pack]={}
        for s in S:
            mm=[dict(m,batches=[list(b) for b in j.ledger.batch_slices(len(m["actions"]),pack)]) for m in metas]
            pp=[predict(i,len(m["actions"]),pack=="certificate") for i,m in enumerate(mm)]
            books[pack][s]=j.SyntheticLedger(s,pack,mm,pp)
    for s in S:
        P=np.stack([xy(x) for x in (1,-2,2,4)])
        cal=np.stack([xy(x) for x in (.5,0,1,3)])
        step=np.stack([xy(.25)]*4)
        n6=cal.copy()
        n6[0]-=step[0]
        swap=cal.copy()
        swap[:3]-=P[:3]
        a=systems[s]=dict(S0=P,C_med=cal,N6=n6,N6_step=step,N6_acted=np.array([1,0,0,0],bool),
            S=swap,S_acted=np.array([1,1,1,0],bool),S_best=np.array([32,32,32,-1],np.int64),
            M1=cal.copy(),M2=n6.copy(),N6_1se=n6.copy(),
            P_del=np.full(4,-1,np.int64),G_direct=np.full(4,-1,np.int64),
            menu_rows=np.array([32,33]*3,np.int64),menu_offsets=np.array([0,2,4,6,6],np.int64))
        for control in ("WN6_system","WN6_recording","WS_system","WS_recording"):
            a[control]=np.zeros(4,bool)
    labels=j.SyntheticLabels([w["label_key"] for w in windows],np.zeros((4,30,2)),np.ones((4,30),bool))
    speeds={w["window_id"]:v for w,v in zip(windows,[1,2,6,.25])}
    return windows,systems,books,labels,speeds

class FaultSink(j.MemoryReceipt):
    def __init__(self,fail):
        super().__init__()
        self.fail=fail
    def commit(self,key,raw):
        if key==self.fail:
            raise OSError("synthetic write failure")
        return super().commit(key,raw)

def preflight():
    check("P0 r2 pins",len(j.PINS),10)
    check("P0 real disabled",j.REAL,None)
    must_reject("P0 production",lambda:j.run("real"),PermissionError)
    for key in ("packing","order","kept","best","speed"):
        w,a,b,y,v=fixture()
        cert=b["certificate"][S[0]]
        if key=="packing":
            cert.seed=S[1]
        if key=="order":
            cert.windows[0]["input_sha256"]=list(reversed(cert.windows[0]["input_sha256"]))
        if key=="kept":
            cert.predictions[0].kept[0,2]=11
        if key=="best":
            a[S[0]]["S_best"][0]=1
        if key=="speed":
            v.pop(w[2]["window_id"])
        expected=j.j2.Refused if key=="best" else ValueError
        must_reject("P0 "+key,lambda:j.synthetic_join(w,a,b,y,v,j.MemoryReceipt()),expected)
        check("P0 unopened "+key,y.opens,0)
    sink=FaultSink("SCORES")
    must_reject("P0 seal",lambda:j.synthetic_join(*fixture(),sink),OSError)
    check("P0 no supplement",list(sink.data),["formal","certificate"])

def domains(r,source,sink):
    w,a,b,y,v=source
    t=r["items"]
    check("P0 full support",r["missing"],{})
    check("P0 original order",list(sink.data)[:3],["formal","certificate","SCORES"])
    check("P0 reads",(y.opens,set(tuple(led.calls) for g in b.values() for led in g.values())),(1,{(2,2,2,2)}))
    check("P0 private readback",all(sink.data[k]==j.encoded(x) for k,x in t.items()),True)
    check("P0 original scalar count",len(json.loads(sink.data["formal"])["schema"]),6)
    check("P0 cleanup",j.j2._JOB,{})
    must_reject("P0 label reuse",lambda:y.consume(y.keys),ValueError)
    for name,prefix in (("formal",F),("certificate",C)):
        check("P0 "+name+" arm count",
            sum(k.split("/")[-1] in (*j.j2.TRAJECTORY_ARMS,"S") and k.startswith(name+"/") for k in t),96)
    check("P1 true/forced/mode",tuple(t[F+"donor"][k] for k in
        ("H","H_prime","H_nat_prime","H_C_prime","AM_prime","outside")),(1000.,1000.,1000.,500.,500.,True))
    check("P1 same 20 draws",t[F+"donor"]["draw"],(1,)*20)
    want=[(2,"agent2","outside"),8,(3,"agent3","outside"),(3,"agent3","outside")]
    check("P1 four winners",all(row==want for row in t[F+"donor"]["winners"]),True)
    check("P1 zero scale signed",t["formal/20261006/1/donor"]["AM_prime"],-2000.)
    check("P1 absent pool",t["formal/20261006/2/donor"]["AM_prime"],None)
    check("P1 inactive absent pool",t["formal/20261006/3/donor"]["AM_prime"],0.)
    require_identity=lambda obs: check("P1 wrong winner",obs,want)
    bad=want.copy()
    bad[0]=(1,"agent1","outside")
    must_reject("P1 fixed true winner",lambda:require_identity(bad),AssertionError)
    check("P2 formal raw weighted",t[F+"S0"]["weighted_ade_mm"],3500.+4000.*2**-24)
    check("P2 kept minimum",t[F+"S0"]["minade_mm"],2000.)
    check("P2 S selected",(t[F+"S"]["row"],t[F+"S"]["top1"],t[F+"S"]["weighted_ade_mm"],
        t[F+"S"]["minade_mm"],t[F+"S"]["top1_endpoint_3s_mm"]),(32,3,1250.,500.,500.))
    check("P2 certificate mode fixed row",(t[C+"S0"]["top1"],t[C+"S"]["row"],t[C+"S"]["top1_ade_mm"]),(4,32,375.))
    check("P2 S0 SSE",t[F+"sse_mm2"],30000000.)
    check("P2 renormalization detected",t[F+"S0"]["weighted_ade_mm"]/(1+2**-24) != 3500.+4000.*2**-24,True)
    check("P3 exact native",t[F+"bounds"][0]["top1_ade_mm"],0.)
    for p in (F,C):
        row=t[p+"bounds"][32]
        check("P3 switched anchor "+p,"native_winner_ade_mm" in row,True)
    check("P3 unchanged anchor","native_winner_ade_mm" in t[F+"bounds"][0],False)
    check("P3 raw anchors",
        tuple(json.loads(sink.data[pk])["scores"][str(S[0])][0][0][3][32] for pk in j.PACKINGS),(3000.,5000.))
    center=json.loads(sink.data["formal"])["scores"][str(S[0])][0][0][0][1]
    radius=t[F+"bounds"][1]["top1_ade_mm"]
    with localcontext() as ctx:
        ctx.prec=80
        d=abs(Decimal(center)-Decimal(2).sqrt()*1000)
        check("P3 irrational outward and zero-radius mutation",Decimal(0)<d<=Decimal(radius),True)
    check("P3 switched finite all",all(math.isfinite(x) and x>=0 for k,rows in t.items()
         if k.endswith("/bounds") for a0 in rows for x in a0.values()),True)
    z=b["formal"][S[0]].predictions[0]
    fine_y=np.zeros((30,2))
    fine_y[:,0]=2.**-160
    line=j.scoring.loss_row(z[0][0],z[1][0],fine_y,0,z.kept[0])[0]
    q=j.rational_radii(z[0][0],z[1][0],fine_y,line,z.kept[0],0)
    check("P3 binary64 fine label strictly positive radius",0.<q["top1_ade_mm"]<1e-8,True)
    for key,x in ((F,-500.),(C,-375.)):
        check("P4 N6 signed "+key,(t[key+"n6_start"]["best_mm"],t[key+"n6_start"]["chosen_mm"]),(0.,x))
    check("P4 all swaps no deletions",list(t[F+"n6_start"]["gain_mm"])==list(range(32,63)),True)
    check("P4 closed empty",t["formal/20261006/3/n6_start"],dict(gain_mm={},best_mm=0.,chosen_mm=0.))
    check("P4 origin mutation detected",t[F+"n6_start"]["chosen_mm"] != 0.,True)
    check("P4 inactive N6 exact",t["formal/20261006/1/n6_start"]["gain_mm"][32],-2000.)
    check("P4 summaries",sum("/tables/" in k for k in t),16)
    check("P4 no drop",t["formal/tables/chosen_mm"]["average"]["point"],-625.)
    check("P4 unusable small day retained",t["formal/tables/chosen_mm"]["average"]["day"]["usable"],False)

def paired():
    windows=[dict(city=city,vehicle_day=f"day{x}-{i}",vehicle=f"V{x}-{i}",date=f"D{x}-{i}",
                  recording=f"r{x}-{i}") for x,city in enumerate(j.day.CITIES) for i in range(6)]
    vals={s:[float(i+10*k) for i in range(30)] for k,s in enumerate(S)}
    out=j.table(windows,vals)
    check("P4 paired average",out["average"]["point"],24.5)
    check("P4 shared draws",len({z["day"]["index_sha256"] for z in out.values()}),1)
    check("P4 both bands",all(z["day"]["usable"] and z["cluster"]["usable"] for z in out.values()),True)
    vals[S[0]][0]=None
    out=j.table(windows,vals)
    check("P4 no two-seed shortcut",(out["average"]["point"],out[str(S[1])]["point"]),(None,24.5))
    distinct=[dict(windows[0],recording="a"),dict(windows[0],recording="a"),
              dict(windows[0],recording="b"),windows[1]]
    d=j.table(distinct,{s:[0.,0.,4.,8.] for s in S})
    check("P4 nested weighting",d["average"]["point"],5.)
    d=j.donor_draws([dict(window_id=str(i),vehicle_day=x) for i,x in enumerate(["a","a","c","d","e"])],
                    [.5,1,5.,4.,float("nan")],[True]*5,[0,1,1,2,3],S[0])
    check("P1 opposite-day positive donors, invalid and boundary speeds",
          (d[0]==(3,)*20,d[2],d[3]==(1,)*20,d[4]),(True,None,True,None))

def fault(reference):
    fail=F+"bounds"
    sink=FaultSink(fail)
    out=j.synthetic_join(*fixture(),sink)
    check("P5 isolation",out["missing"],{fail:"OSError"})
    check("P5 sealed unchanged",out["main"],reference["main"])
    check("P5 independent equal",j.encoded(out["items"])==j.encoded({k:x for k,x in reference["items"].items()
          if k!=fail}),True)
    check("P5 no residual context",j.j2._JOB,{})

if __name__=="__main__":
    print("Synthetic only",sys.version,np.__version__,scipy.__version__,flush=True)
    preflight()
    source,sink=fixture(),j.MemoryReceipt()
    r=j.synthetic_join(*source,sink)
    domains(r,source,sink)
    paired()
    fault(r)
    print("RESULT: PASS")
