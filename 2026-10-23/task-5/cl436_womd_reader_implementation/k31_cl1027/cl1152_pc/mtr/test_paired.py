"""Only generated arrays and CL1114's stored synthetic windows."""
from dataclasses import replace
import json
from pathlib import Path
import numpy as np
import shutil
from paired_mtr import A,Phase,paired,apply_formal_choices

HERE=Path(__file__).resolve().parent
BASE=HERE.parents[1]/"cl1114_h/mtr/records/first"
DEST=HERE/"records/synth01"
IDS=["synth-A","synth-B"]

def eq(case,obs,exp):
    print(case,"observed",obs,"expected",exp,flush=True)
    assert obs==exp, case

def reject(case,fn,reason):
    try: fn()
    except A.Reject as err: got=str(err)
    else: got="accepted"
    eq(case,got,reason)

def fixture(role):
    cert=role=="certificate"
    root=DEST/role
    shutil.copytree(BASE/role,root)
    receipt={"model":"synthetic","readback":"PASS"}
    (root/"READBACK.json").write_text(json.dumps(receipt))
    inp=BASE/"INPUT.json"
    sel=BASE/"SELECTION.json"
    head=json.loads((root/"HEADER.json").read_bytes())
    b=head["model"].copy()
    for p in (inp,sel,root/"READBACK.json",root/"HEADER.json",root/"RUN_IDENTITY.json",root/"LEDGER.jsonl"):
        b[p.name+"_sha256"]=A.sha(p.read_bytes())
    eq(role+" input",b["INPUT.json_sha256"],"95a5bb7520d1c5dc80184af49618cdf5ed312a0a07472e6414ef5232dc775611")
    eq(role+" ledger",b["LEDGER.jsonl_sha256"],("2083b3adb1f833e9a8b702a16eb9d6adb9c03790e38a27fc4d62e2238b12756c" if cert else
                                              "b03ce3b66531de6bfdd680d43d017f87847c4bef0a8c6dacafcb1b642c4098bb"))
    packets=[]
    blocks=[]
    for item in json.loads(inp.read_bytes())["windows"]:
        m=item["meta"]
        active=list(filter(None,m["slot_ids"]))
        n=len(active)-1
        keys=[(m["window_id"],i,active[i]) for i in range(1,n+1)]
        after=[]
        for j in range(1,n+1):
            ordered=active.copy()
            ordered.append(ordered.pop(j))
            after.append(tuple(ordered))
        p=np.zeros((n,64),np.float32)
        p[:,[4,9]]=0.5
        t=np.zeros((n,64,30,2),np.float32)
        t[:,4,:,0]=9.
        # Synthetic S0 has ADE 9. Formal gains for slots 1 and 2 are 1,2.
        # Certificate prefers slot 1, but must retain formal choice slot 2.
        t[0,4,:,0],t[1,4,:,0]=(4.,11.) if cert else (8.,7.)
        r=np.tile(np.array([9,4,1,3,5,8],np.int64),(n,1))
        y=dict(probs=p,traj=t,kept_ids=r,top1=np.full(n,4,np.int16),kept_traj=t[np.arange(n)[:,None],r])
        packets.append(dict(packing=role,window_id=m["window_id"],keys=keys,post_occupied=after,
                            frame=m["frame"],input_sha256=item["sha256"],batches=[1]*n if cert else [n],
                            arrays=y,seed=b["seed"],checkpoint_sha256=b["checkpoint_sha256"]))
        blocks.append(A.digest_json([keys,A.sha(p.tobytes()),A.sha(t.tobytes()),A.sha(r.tobytes())]))
    env=dict(host="synth-pc",card="fixture",env_sha256=A.sha(b"env"),
             config_sha256=A.sha(b"config"),checkpoint_sha256=b["checkpoint_sha256"])
    evidence=dict(seed=b["seed"],packing=role,input_sha256=b["INPUT.json_sha256"],
                  checkpoint_sha256=b["checkpoint_sha256"],reference_header=b["HEADER.json_sha256"],
                  probe=env.copy(),run=env.copy(),readback="PASS",passed_before_launch=True,
                  mismatches=0,negative_controls=[True,True],verified_keys=expected_count(),
                  expected_keys=expected_count(),method=role,reference_windows=32,
                  order_blocks_sha256=A.digest_json(blocks))
    return Phase(root,inp,sel,b,A.digest_json(evidence),evidence,lambda:iter(packets))

def expected_count():
    # Normalized synthetic host evidence only. This test does not perform a GPU probe.
    return 32

def change(phase,**kw):
    e=dict(phase.evidence,**kw)
    return replace(phase,order_sha=A.digest_json(e),evidence=e)

def corrupt(phase,**kw):
    packets=list(phase.order_windows())
    packets[0]=dict(packets[0],**kw)
    return replace(phase,order_windows=lambda:iter(packets))

def main():
    f,c=fixture("formal"),fixture("certificate")
    events=[]
    def emit(rec):
        events.append((rec["role"],rec["windows"],rec["main_actions"],rec["order_actions"]))
        return True
    def whole(left=f,right=c,get=lambda w:np.zeros((30,2)),ack=emit):
        events.clear()
        return paired(left,right,IDS,get,ack)
    formal,cert=whole()
    eq("order of receipts",events,[("formal",2,159,33),("certificate",2,159,33)])
    eq("full and padded O counts",[len(formal[w]["keys"][1]) for w in IDS],[31,2])
    choices={w:("order",formal[w]["keys"][1][np.argmax(formal[w]["order_gain_m"])]) for w in IDS}
    eq("fixed formal winner",apply_formal_choices(formal,cert,choices),{w:(2.,-2.) for w in IDS})
    eq("main actions",apply_formal_choices(formal,cert,{w:("main",(1,1,-1)) for w in IDS}),{w:(1.,1.) for w in IDS})
    ff,cc=whole(get=lambda w:np.zeros((30,2)) if w==IDS[0] else None)
    eq("common support",apply_formal_choices(ff,cc,{IDS[0]:choices[IDS[0]]}),{IDS[0]:(2.,-2.)})
    reject("changed choice support",lambda:apply_formal_choices(ff,cc,choices),"choice support")
    reject("no formal ack",lambda:whole(ack=lambda rec:False),"receipt acknowledgment")
    reject("H1 bit differs",lambda:whole(left=change(f,mismatches=1)),"host result")
    eq("no receipt before formal",events,[])
    reject("H2 negative missed",lambda:whole(right=change(c,negative_controls=[True,False])),"host result")
    eq("formal independent",events,[("formal",2,159,33)])
    reject("H3 card changed",lambda:whole(right=change(c,probe=dict(c.evidence["probe"],card="other"))),"host check")
    reject("receipt digest",lambda:whole(right=replace(c, order_sha="f"*64)),"order receipt pin")
    reject("different support",lambda:whole(get=(lambda seq=iter([1,1,1,0]):lambda wid:np.zeros((30,2)) if next(seq) else None)()),"paired support")
    packet=next(c.order_windows())
    reject("missing last key",lambda:whole(right=corrupt(c,keys=packet["keys"][:-1])),"order keys")
    bad=packet["keys"].copy()
    bad[0]=(IDS[0],1,"other")
    reject("wrong original",lambda:whole(right=corrupt(c,keys=bad)),"order keys")
    reject("joined certificate",lambda:whole(right=corrupt(c,batches=[31])),"order packing")
    reject("edit",lambda:whole(right=corrupt(c,post_occupied=packet["post_occupied"][::-1])),"order edit")
    reject("wrong order witness",lambda:whole(right=change(c,order_blocks_sha256="a"*64)),"order block digest")
    reject("missing order window",lambda:whole(right=replace(c,order_windows=lambda:iter([packet]))),"order coverage")
    z=change(f,method="Z-1",reference_windows=5858,full_coverage=True)
    eq("formal Z-1 allowed",len(whole(left=z)[0]),2)
    reject("certificate cannot use Z-1",lambda:whole(right=change(c,method="Z-1",full_coverage=True)),"probe scope")
    print("CL1152 MTR PC SYNTHETIC PASS. No real host check or order format assertion.")

if __name__=="__main__":main()
