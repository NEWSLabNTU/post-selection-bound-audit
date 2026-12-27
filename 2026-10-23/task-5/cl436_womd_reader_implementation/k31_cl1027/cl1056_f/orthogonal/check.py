"""CL1053 isolated PC run; no real input, truth path, or server execution."""
import os
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
os.environ["CUDA_VISIBLE_DEVICES"]=""
import ctypes,hashlib,importlib.util,json,sys,time,__future__
from pathlib import Path
from unittest.mock import patch
import numpy as np
import generate as g

HERE=Path(__file__).resolve().parent
OLD=HERE.parents[1]/"cl1036_d/candidate/reader.py"
assert hashlib.sha256(OLD.read_bytes()).hexdigest()=="b9c10bb6ab9f589e8e1fef1ee29e253ec9e42b71eb30a14b5aab8685abea3efd"
spec=importlib.util.spec_from_file_location("reader_cl1036",OLD)
r=importlib.util.module_from_spec(spec);sys.modules[spec.name]=r;spec.loader.exec_module(r)
if sys.version_info<(3,10):
    source=r.DEV/"cl298/analysis_core.py"
    spec=importlib.util.spec_from_file_location("analysis_core",source)
    mod=importlib.util.module_from_spec(spec);sys.modules[spec.name]=mod
    exec(compile(source.read_bytes(),str(source),"exec",flags=__future__.annotations.compiler_flag),mod.__dict__)
import cl298_core as core
import cl245_core as z
import cl244_core as q
from analysis_core import correction_tables

def peak_mib():
    # Windows PROCESS_MEMORY_COUNTERS, per fresh child (PeakWorkingSetSize).
    class PM(ctypes.Structure):
        _fields_=[("cb",ctypes.c_ulong),("faults",ctypes.c_ulong)]+[(name,ctypes.c_size_t) for name in
          ("peak","working","qpeak","q","npeak","np","page","pagepeak")]
    pm=PM();pm.cb=ctypes.sizeof(PM)
    k=ctypes.WinDLL("kernel32");k.GetCurrentProcess.restype=ctypes.c_void_p
    assert ctypes.WinDLL("psapi").GetProcessMemoryInfo(ctypes.c_void_p(k.GetCurrentProcess()),ctypes.byref(pm),pm.cb)
    return round(pm.peak/2**20,1)

def eq(key,obs,exp):
    print(key,"observed",obs,"expected",exp,flush=True)
    assert obs==exp,key

def rejected(key,fn):
    try:
        fn()
    except AssertionError as err:
        print(key,"observed REJECT",str(err),"expected REJECT",flush=True)
    else:
        raise AssertionError(key+" false pass")

def audit_open():
    attempts=[]
    allowed=(HERE/"records").resolve()
    def hook(event,args):
        if event!="open" or not isinstance(args[0],(str,bytes)):
            return
        p=Path(os.fsdecode(args[0]))
        lower=str(p).lower()
        # Installed/read-only code imports are allowed, but no real data root
        # or truth/holdout/sealed data path is allowed to reach an open().
        bad=any(x in lower for x in ("cl250_womd_eval_ledger_forward","cl149_seed2_usability_gate",
                                     "womd_eval","truth","holdout","sealed","confirm_set"))
        if bad:
            attempts.append(str(p))
            raise PermissionError("protected path blocked before open")
        flags=args[2]
        if isinstance(flags,int) and flags & (os.O_CREAT|os.O_TRUNC|os.O_APPEND|os.O_WRONLY|os.O_RDWR):
            if not p.resolve().is_relative_to(allowed):
                raise PermissionError("write outside synthetic records")
    sys.addaudithook(hook)
    try:
        open(allowed/"truth_probe_DOES_NOT_EXIST","rb")
    except PermissionError:
        pass
    else:
        raise AssertionError("audit negative")
    return attempts

def band(values):
    # Registered same scene-equal deterministic re-draw and quantiles.
    rng=np.random.default_rng(20261115)
    chunks=[values[rng.integers(0,len(values),(100,len(values)))].mean(1) for _ in range(200)]
    return tuple(float(v) for v in np.quantile(np.concatenate(chunks),[.025,.975]))

def main(case):
    started=time.perf_counter()
    attempts=audit_open()
    seed=r.common.SEEDS[0]
    model=r.MODELS["NDPNet"]
    rows,actions,targets,speeds,X,oracle=[],[],[],[],[],[]
    planted=0
    input_hash=hashlib.sha256()
    for i,m in enumerate(g.roster(r.common.fold_of,seed)):
        synt,det,choice=g.implant(m,m["xy0"],case,seed)
        public,base,act,views,trans=r.score_scene(m,g.raw_predictions(m,r.menu,model),synt,model,i)
        rows.append(public);actions.append(act);targets.append(trans)
        input_hash.update(repr((m["id"],m["fold"],m["index_number"],m["slots"],m["outside"])).encode())
        input_hash.update(act["Y"].astype("<f8").tobytes())
        speeds.append(m["speed"]);X.append(views["geometry"])
        # Independent scalar oracle computed without fit/core.
        err0=np.hypot(*(m["xy0"]-synt).T).mean()
        err1=np.hypot(*(det-synt).T).mean()
        oracle.append(1000*(err0-err1));planted+=choice is not None
    eq("rows",len(rows),g.WINDOWS)
    print("CL1056_INPUT_ROSTER_SHA",input_hash.hexdigest(),flush=True)
    folds=np.array([x["fold"] for x in rows])
    print("fold_n",np.bincount(folds),"expected all five represented",flush=True)
    print("path_prepare_seconds",time.perf_counter()-started,flush=True)
    X=np.asarray(X); D={}; mask_calls=[]
    old_score=core.score_ext
    def score(*args,**kw):
        # Existing debug hook exposes only in-memory synthetic fitted correction.
        return old_score(*args,**dict(kw,_debug=D,log=lambda v: print(v,flush=True)))
    # A5: bind each eligible mask before correction-table construction.
    def maskcheck(dev,keys,elig):
        for K in keys:
            expect=dev.repl & ~np.isin(dev.fold,sorted(K))
            assert np.array_equal(elig[K],expect),"outer-fold row in correction fit"
    def tables(dev,E,keys,elig,strict):
        maskcheck(dev,keys,elig)
        mask_calls.append(len(keys))
        if case=="P0":
            K=next(k for k in keys if len(k)==1)
            h=dict(elig);h[K]=h[K].copy()
            j=int(np.flatnonzero(dev.repl & np.isin(dev.fold,sorted(K)))[0])
            h[K][j]=True
            print("A5 injected held row",j,"observed mask true expected false",flush=True)
            rejected("A5",lambda:maskcheck(dev,keys,h))
        return correction_tables(dev,E,keys,elig,strict)
    # A6: use the actual consumer and isolate one abstention.
    if case=="P0":
        G=np.array([8.,3.]); on=np.array([False,True]); inc=np.array([9.,2.])
        def check_abs(v):assert v[0]==8. and v[1]==5.,"abstention must retain C-eval"
        val=z.total_with_action(G,on,inc); check_abs(val)
        print("A6 observed",val.tolist(),"expected",[8.,5.],flush=True)
        val[0]=0.;rejected("A6",lambda:check_abs(val))
        # All replacements tied and worse than S0, winner must be first true replacement.
        Y=np.zeros((4,30,2));Y[1,:,0]=2.;Y[2:,:,0]=1.
        sw=np.array([False,False,True,True])
        pri=np.zeros((1,30,2))
        def check_first(p):
            score,j=p
            assert j.tolist()==[0] and score[0]<0,"non-replacement or wrong first maximum"
        val=core.score_menu(Y,0,sw,pri);check_first(val)
        print("A7 observed score/index",val,"expected negative first replacement",flush=True)
        bad=sw.copy();bad[0]=True
        rejected("A7",lambda:check_first(core.score_menu(Y,0,bad,pri)))
    with patch.object(core,"score_ext",score),patch.object(core.AC,"correction_tables",tables):
        result=r.fit(rows,actions,targets,speeds,X,None)
    eq("A5 real table call count",len(mask_calls),1)
    CE,N6,S=result.baseline,result.totals["N6|F0"],result.totals["S|F0"]
    if case=="P0":
        pos=np.flatnonzero(~result.acted["S|F0"])
        eq("A6 real decisions retain base",bool(np.array_equal(S[pos],CE[pos])),True)
        print("A6 real abstaining windows",len(pos),flush=True)
    # CL1056 stdout-only diagnostic; independent per-window arithmetic.
    grouping=np.array([(m["speed"], int(m["context"][0])) for m in g.roster(r.common.fold_of,seed)])
    picked=result.s_choice
    active=result.acted["S|F0"]
    additive=result.increments["S|F0"]
    raw=np.zeros(len(rows)); check_add=np.zeros(len(rows)); noiseless_menu=np.zeros(len(rows))
    for k,m in enumerate(g.roster(r.common.fold_of,seed)):
        a=actions[k]; paths=a["Y"]; cand=np.flatnonzero(a["kind"]==2)
        _, clean, _=g.implant(m,m["xy0"],case,seed)
        clean_local=clean-m["origin"]
        f=lambda e: np.linalg.norm(e,axis=-1).mean(axis=-1)
        noiseless_menu[k]=1000*(f(paths[0]-clean_local)-f(paths[cand]-clean_local).min())
        if active[k]:
            delta=paths[cand[int(picked[k])]]-paths[0]
            e=paths[0]-targets[k]
            raw[k]=1000*(f(e)-f(e+delta))
            rt=D["Rout"][k]
            check_add[k]=1000*(f(rt)-f(rt+delta))
    delta_gain=check_add-raw
    ideal=np.asarray(oracle)
    missing=ideal-N6
    for v,sgn in [(v,sgn) for v in g.SPEEDS for sgn in (1,-1)]:
        sel=(grouping[:,0]==v)&(grouping[:,1]==sgn)
        took=sel&active
        jc={int(j)+1:int(np.sum(picked[took]==j)) for j in np.unique(picked[took])}
        means={key:float(vals[sel].mean()) for key,vals in dict(CE=CE,N6=N6,S=S,
              ideal_noiseless_path_against_synthetic=ideal, best_noiseless_raw_menu=noiseless_menu,
              selected_raw=raw,outer_residual_interaction=delta_gain,selected_residual=check_add,
              N6_missing=missing).items()}
        print("CL1056_GROUP",json.dumps(dict(speed=v,sign=sgn,windows=int(sel.sum()),
            abstain=int((sel&~active).sum()),chosen_slot_counts=jc,means=means),sort_keys=True),flush=True)
    print("CL1056_RECONCILE",json.dumps(dict(residual_gain_max_error_mm=float(abs(additive-check_add).max()),
        S_max_error_mm=float(abs(S-CE-raw-delta_gain).max()),CE=float(CE.mean()),N6=float(N6.mean()),
        S=float(S.mean()),oracle=float(ideal.mean()),raw=float(raw.mean()),interaction=float(delta_gain.mean()),
        weighted_noiseless_best=float(noiseless_menu.mean()),N6_noiseless_path_residual_mm=float(missing.mean()),
        unique_fold_count=int(len(np.unique(folds)))),sort_keys=True),flush=True)
    val=r.contrasts(CE,N6,S)
    def s(x): return dict(mean=float(x.mean()),band=band(x))
    w4,w2=s(val["W4"]),s(val["W2"])
    # A4 single fault at the outer N6 apply interface. Keep the original
    # fit, gate and selected correction; only negate the applied direction.
    E=D["Rout"]; C=D["c6_out"]
    reverse=1000*(np.linalg.norm(E,axis=-1).mean(1)-np.linalg.norm(E+C,axis=-1).mean(1))
    check=1000*(np.linalg.norm(E,axis=-1).mean(1)-np.linalg.norm(E-C,axis=-1).mean(1))
    assert np.allclose(check,val["W4"],rtol=0,atol=1e-8)
    w4_swap=r.contrasts(N6,CE,S)["W4"]
    w2_swap=r.contrasts(CE,S,N6)["W2"]
    eq("A1 sign swap",bool(np.allclose(w4_swap,-val["W4"])),True)
    eq("A2 sign swap",bool(np.allclose(w2_swap,-val["W2"])),True)
    print("CL1056_FAULTS",json.dumps(dict(A1_original=w4["mean"],A1_swapped=float(w4_swap.mean()),A2_original=w2["mean"],A2_swapped=float(w2_swap.mean()),A4_original=w4["mean"],A4_reversed=float(reverse.mean())),sort_keys=True),flush=True)
    expect=np.array([CE.mean(),N6.mean(),S.mean()])
    def gain_check(x):assert np.allclose(x,expect) and np.any(x>0),"aggregate gains reversed"
    gain_check(expect)
    print("A3 mean arm gains",expect.tolist(),"injected",(-expect).tolist(),flush=True)
    rejected("A3",lambda:gain_check(-expect))
    if case=="P0":
        passed=w4["band"][0]<=0.
    elif case in g.AMPLITUDES:
        passed=w4["band"][0]>0. and w2["mean"]<=0.
        def positive(x): assert float(x.mean())>0,"W4 direction"
        rejected("A1 P1",lambda:positive(w4_swap))
        rejected("A4 P1",lambda:positive(reverse))
        assert reverse.mean()<0.
        # A2: if W2 is zero, swapping leaves it zero and this control
        # cannot reject. Record it without relabelling absence as success.
        def negative(x):assert float(x.mean())<0,"W2 direction"
        if w2["mean"]<0:rejected("A2 P1",lambda:negative(w2_swap))
        else: passed=False
        if case=="P1b":
            earlier=json.loads((HERE/"records"/"P1a.json").read_text(encoding="utf8"))
            passed=passed and earlier["property_pass"] and w4["mean"]>earlier["W4"]["mean"]
            print("CL1056_W4_AMPLITUDE",earlier["W4"]["mean"],w4["mean"],flush=True)
    else:
        passed=w2["band"][0]>0.
        def positive(x):assert float(x.mean())>0,"W2 direction"
        rejected("A2 P2",lambda:positive(w2_swap))
    result=dict(case=case,windows=len(rows),fold_n=np.bincount(folds).tolist(),planted=planted,
          W4=w4,W2=w2,reverse_W4=float(reverse.mean()),swapped_W4=float(w4_swap.mean()),
          swapped_W2=float(w2_swap.mean()),known_total_gain_mm=float(np.mean(oracle)),
          reader_total_gain_mm=float((S if case=="P2" else N6).mean()),
          machine=os.environ.get("COMPUTERNAME"),numeric_threads=1,seconds=time.perf_counter()-started,
          peak_working_set_MiB=peak_mib(),property_pass=bool(passed))
    result["ratio"]=result["reader_total_gain_mm"]/result["known_total_gain_mm"] if result["known_total_gain_mm"]>0 else None
    eq("file audit protected opens blocked; authorized opens",len(attempts),1)
    print("CL1053_CASE",json.dumps(result,sort_keys=True),flush=True)
    (HERE/"records"/f"{case}.json").open("x",encoding="utf-8").write(json.dumps(result,sort_keys=True)+"\n")
    if not passed:raise AssertionError(case+" registered property not established")

if __name__=="__main__":main(sys.argv[1])
