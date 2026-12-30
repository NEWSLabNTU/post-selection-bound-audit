"""Signed MTR method. Synthetic-only. Head and summaries follow join3.synthetic_join."""
from core_n import j, S, need, feature, shift_origin, pools, facts, retain, arm, support
import numpy as np
from math import fsum
require, SYSTEMS, PACKINGS, j2 = need, S, j.PACKINGS, j.j2
checked_commit, encoded, table = j.checked_commit, j.encoded, j.table
SyntheticLedger,SyntheticLabels=j.SyntheticLedger,j.SyntheticLabels
action_key,replacements,choose,N,mean=j.action_key,j.replacements,j.choose,j.N,j.mean
NOTE=j.NOTE
def reselect(pred, a, i, meta, y, draw, native, labels, ade, pack):
    t, _, top = pred
    P, C = native[i], shift_origin(a,i,native[i],pack)
    raw = j2.top1(pred)
    R = [(action_key(meta["actions"][j]), raw[j]) for j in replacements(meta)]
    cal = [(key, v-(a["S0"][i]-a["C_med"][i])) for key,v in R]
    modes = [(int(q),t[0,q].astype(np.float64)) for q in sorted(pred.kept[0])]
    acted = bool(a["S_acted"][i])
    ans = dict(H=choose(P,R,y)[0], H_nat=choose(P,modes,y)[0], H_C=choose(C,cal,y)[0],
               AM=choose(C,cal,y,True)[0] if acted else 0., outside=int(top[0]) not in pred.kept[0],
               draw=None, winners=None, H_prime=None, H_nat_prime=None, H_C_prime=None,
               AM_prime=None if acted else 0.)
    if draw is None:
        return ans
    require(len(draw)==N and all(d!=i and np.isfinite(ade[d]) and
            (ade[d]>0 or (pack=='certificate' and ade[d]==0)) for d in draw), "donor draw")
    # The formal index stream is fixed. None here means missing, never a new donor.
    values=[[],[],[],[]]
    keys=[]
    zero=[]
    absent=[]
    cal_scale=j2.ade(C,y)
    for pos,d in enumerate(draw):
        if ade[d]==0:
            # Zero direction is genuinely unobserved. With zero *recipient*
            # scale the target is the origin for every unit direction.
            zero.append(pos)
            yp=P if ade[i]==0 else None
            yc=C if cal_scale==0 else None
        else:
            e=native[d]-labels[d]
            yp=P-e*(ade[i]/ade[d])
            yc=C-e*(cal_scale/ade[d])
        def one(start,options,target,forced=False):
            if not options and not forced:return (0.,None)
            if target is None:return (None,None)
            return choose(start,options,target,forced)
        row=(one(P,R,yp),one(P,modes,yp),one(C,cal,yc),
             one(C,cal,yc,True) if acted else (0.,None))
        keys.append([key for _,key in row])
        for column,(amount,key) in enumerate(row):
            values[column].append(amount)
            if amount is None:absent.append((pos,column))
    ans.update(draw=draw,winners=keys)
    if zero:
        # (zero-based draw, menu column) disambiguates missing from abstention.
        ans.update(undefined_direction=tuple(zero),unavailable=tuple(absent))
    for name,seq in zip(('H_prime','H_nat_prime','H_C_prime','AM_prime'),values):
        ans[name]=None if any(x is None for x in seq) else mean(seq)
    return ans

def amounts(windows,valid,replace,streams):
    # Presence still depends on the formal draw alone. Aggregate missing values
    # on that exact support, without allowing a changed denominator.
    ans=support(windows,valid,replace,streams)
    if any(x and 'undefined_direction' in x for s in S for x in streams[s]):
        ans['direction_counts']={str(s):dict(
            recipients=sum(bool(x and 'undefined_direction' in x) for x in streams[s]),
            positions=sum(len(x.get('undefined_direction',())) for x in streams[s] if x),
            undefined_means={key:sum(bool(x and 'undefined_direction' in x and x[key] is None) for x in streams[s])
                             for key in ('H_prime','H_nat_prime','H_C_prime','AM_prime')})
            for s in S}
    return ans


def synthetic_join(windows, systems, books, labels, sink, extra=None):
    """Only the in-memory, bounded stand-in case. No file-backed join in this build."""
    n = len(windows)
    require(type(labels) is SyntheticLabels and 0 < n <= 64 and not j2._JOB, "synthetic only")
    require(set(systems) == set(SYSTEMS) and set(books) == set(PACKINGS), "systems and packings")
    require(len({w["window_id"] for w in windows}) == len({w["label_key"] for w in windows}) == n,
            "key uniqueness")
    for w in windows:
        require(w["recording"].startswith("SYNTH-"), "mock key only")
    speeds={s:feature(windows,systems[s]) for s in SYSTEMS}
    require(all(np.array_equal(v,speeds[SYSTEMS[0]],equal_nan=True) for v in speeds.values()),"shared-speed")
    for p in PACKINGS:
        require(set(books[p]) == set(SYSTEMS), "packing incomplete")
        for s in SYSTEMS:
            led = books[p][s]
            require(type(led) is SyntheticLedger, "mock ledger only")
            led.check(s,p,windows)
            for i,meta in enumerate(led.windows):
                ref = books["formal"][SYSTEMS[0]].windows[i]
                require(meta["actions"] == ref["actions"] and meta["input_sha256"] == ref["input_sha256"],
                        "same physical actions and input identities")
    try:
        j2._JOB.update(windows=windows, systems=systems, ledgers=books["formal"], certificates=books["certificate"])
        rows = {}
        for s,a in systems.items():
            j2.check_system(a,n,[] if "N6_1se" in a else ["N6-1se"])
            rows[s] = [j2.prelabel_window((s,i)) for i in range(n)]
            for i in range(n):
                j2.certificate_window((s,i))
        y,valid = labels.consume([w["label_key"] for w in windows])
        j2._JOB.update(y=y,valid=valid)
        scored, main = {}, {}
        for p in PACKINGS:
            block = {}
            for s in SYSTEMS:
                parts = scored[p,s] = [j2.losses_window((s,i,p)) for i in range(n)]
                block[s] = [(z.tolist(),arms,ends) for z,arms,ends in parts]
            main[p] = checked_commit(sink,p,encoded(dict(schema=j2.SCALARS,rows=rows,scores=block)))
        seal = checked_commit(sink,"SCORES",encoded(main))
        missing, result = {}, {}
        def item(key, calc):
            try:
                rec = calc()
                checked_commit(sink,key,encoded(rec))
                result[key] = rec
            except (ArithmeticError,ValueError,OSError,MemoryError) as exc:
                missing[key] = type(exc).__name__
        locked={}
        for p in PACKINGS:
            streams={}
            for s in SYSTEMS:
                led,a,parts=books[p][s],systems[s],scored[p,s]
                native=[j2.top1(pred)[0] for pred in led.predictions]
                ade=[x[0][0,0] for x in parts]
                try:
                    if p=='formal':
                        _,locked[s]=pools(windows,speeds[s],valid,ade,s)
                    require(s in locked,'formal donor support')
                    draws=locked[s]
                except (ArithmeticError, ValueError, MemoryError) as exc:
                    missing[f"{p}/{s}/draws"]=type(exc).__name__
                    draws=None
                streams[s]=[None]*n
                for i,(meta,pred) in enumerate(zip(led.windows,led.predictions)):
                    key=f"{p}/{s}/{i}/"
                    if not valid[i]:
                        missing[key]="invalid_label"
                        continue
                    z=parts[i][0]
                    item(key+"actions",lambda:retain(meta,pred,y[i],z))
                    item(key+"sse_mm2",lambda:fsum(float(x)**2 for x in ((native[i]-y[i])*1000).flat))
                    if p=='formal':item(key+"facts",lambda:facts(a,i))
                    for name in (*j2.TRAJECTORY_ARMS,"S"):
                        if name=="N6-1se" and "N6_1se" not in a:
                            missing[key+name]="unavailable"
                        else:
                            item(key+name,lambda:arm(pred,a,i,y[i],meta,name))
                    item(key+"n6_start",lambda:j.n6_at(a,i,meta,j2.top1(pred),y[i],z[4]))
                    if draws is not None:
                        item(key+"donor",lambda:reselect(pred,a,i,meta,y[i],draws[i],native,y,ade,p))
                        streams[s][i]=result.get(key+"donor")
                    else:
                        missing[key+"donor"]="draws_failed"
            replace=[bool(replacements(meta)) for meta in books[p][SYSTEMS[0]].windows]
            item(p+"/tables/donor",lambda:amounts(windows,valid,replace,streams))
            def summarize(kind):
                values = {}
                for s in SYSTEMS:
                    v = []
                    for i in range(n):
                        k = f"{p}/{s}/{i}/"
                        if kind in ("chosen_mm","best_mm"):
                            v.append(result.get(k+"n6_start",{}).get(kind))
                        else:
                            metric, base, new = kind
                            b = result.get(k+base,{}).get(metric)
                            t = result.get(k+new,{}).get(metric)
                            v.append(None if b is None or t is None else b-t)
                    values[s] = v
                return table(windows,values)
            for kind in ("chosen_mm","best_mm"):
                item(p+"/tables/"+kind,lambda:summarize(kind))
            for metric in ("weighted_ade_mm","minade_mm","top1_endpoint_3s_mm"):
                for base,new in (("C-med","N6"),("N6","S")):
                    item(f"{p}/tables/{metric}/{new}-{base}",lambda:summarize((metric,base,new)))
        if extra is not None:
            try:
                extra(windows,systems,books,y,valid,item,result,missing)
            except (ArithmeticError, ValueError, MemoryError, OSError) as exc:
                missing["extensions"]=type(exc).__name__
        return dict(label=NOTE,main=seal,missing=missing,items=result)
    finally:
        j2._JOB.clear()
