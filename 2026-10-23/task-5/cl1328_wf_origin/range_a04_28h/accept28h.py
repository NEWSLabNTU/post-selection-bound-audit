"""28H A04 WF routing only. Invented records. No metrics, aggregate or loader."""
from pathlib import Path
import sys
from types import ModuleType
import hashlib
import traceback

D = Path(__file__).resolve().parent


def check(label, expected, observed):
    ok = type(expected) is type(observed) and expected == observed
    print(label,"expected",repr(expected),"observed",repr(observed),
          "MATCH" if ok else "HOLD",file=out,flush=True)
    if not ok:
        raise AssertionError(label)


def pinned(key,path,sha):
    body = path.read_bytes()
    check("source "+key,sha,hashlib.sha256(body).hexdigest())
    check("no prior module "+key,False,key in sys.modules)
    obj = ModuleType(key)
    sys.modules[key] = obj
    exec(compile(body,str(path),"exec"),obj.__dict__)
    return obj


def test():
    h = pinned("history_d1",D.parents[1]/"cl1329_keyan11/range_a04_28d_distance/history_d1.py",
               "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281")
    w = pinned("wf_a04_28h",D/"wf_a04_28h.py","4cdf17be269ff2457666b994b8e5a7ca7834b8198acef014954156e3931b6526")
    cell = w.Cell("WOMD","Wayformer","paper-same")
    grid = tuple(i/10 for i in range(-20,1))
    keys = tuple(w.Key("paper-"+s,100+i,"paper-ego-"+s,"paper-id-"+t)
                 for i,(s,t) in enumerate((("a","z"),("b","x"),("c","b"),("d","a"))))
    names = tuple("paper-slot-%02d"%j for j in range(1,32))
    extra = ("paper-out-x","paper-out-y")
    # Original roster deliberately differs from the order of occupied slots followed by candidates.
    roster = (extra[1],)+names[::-1]+(extra[0],)
    ordered = (
        w.RefRow(keys[0],(keys[0].center_id,)+names,extra,roster),
        w.RefRow(keys[1],(keys[1].center_id,)+names[:2]+(None,)*29,(),names[:2]),
        w.RefRow(keys[2],(keys[2].center_id,)+names,extra,roster),
        w.RefRow(keys[3],(keys[3].center_id,)+(None,)*31,(),()))
    evidence = w.Evidence(cell,ordered,True,True,True,True,True)

    def car(i,x):
        return w.Track(x,(True,)*21,((i,6),)*21)
    ego = tuple(w.Track(k.center_id,(False,)*19+(True,True),
                        ((-4.,0.,None),)*19+((1.,2.,None),(0.,0.,0.))) for k in keys)
    native = tuple(car(i,x) for i,x in enumerate(names,1))
    away = (car(71,extra[0]),w.Track(extra[1],(True,)+(False,)*20,((72,6),)*21))
    frames = w.Stream(cell,(
        w.Frame(keys[0],0,grid,(ego[0],)+native,away,7.0),
        w.Frame(keys[1],0,grid,(ego[1],)+native[:2]+(None,)*29,(),None),
        w.Frame(keys[2],0,grid,(ego[2],)+native,away,0.0),
        w.Frame(keys[3],0,grid,(ego[3],)+(None,)*31,(),1.0)))
    acts = tuple(w.Replacement("R",o,j,x,y)
                 for o,x in enumerate(names,1) for j,y in enumerate(extra))
    menus = w.Stream(cell,(w.Options(keys[0],True,acts),
                           w.Options(keys[1],True,()),
                           w.Options(keys[2],False,acts[:1]),
                           w.Options(keys[3],None,())))
    c, history, opts = w.adapt(evidence,frames,menus)
    check("contract",(h.Contract,"WOMD","Wayformer",0.1,21,True),
          (type(c),c.domain,c.model,c.tick_s,c.history_n,c.history_only))
    check("all four routes",(4,4,4),(len(c.ordered),len(history),len(opts)))
    original = ("paper-a","paper-b","paper-c","paper-d")
    for group,cls in ((c.ordered,h.Ref),(history,h.Window),(opts,h.Menu)):
        check(cls.__name__+" original scene order",(True,original),
              (all(type(x) is cls for x in group),tuple(x.key for x in group)))
    check("WOMD no extra ids",True,all(r.vehicle_day is None and r.recording is None
                                      for r in c.ordered))
    check("ego binding",tuple(k.center_id for k in keys),tuple(a.ego for a in history))
    check("anchor column direct incl missing",(7.,None,0.,1.),tuple(a.anchor_mps for a in history))
    check("clock and ego mask",True,all(a.seconds==grid and
          a.pose==(None,)*19+((1.,2.,None),(0.,0.,0.)) for a in history))
    check("roster without ego",(roster,names[:2],roster,()),tuple(r.roster for r in c.ordered))
    check("pool position and id",True,all(tuple(x for x,_ in a.others)==ref.roster
          for ref,a in zip(c.ordered,history)))
    expected_history = ((extra[1],((72,6),)+(None,)*20),)+tuple(
        (names[i-1],((i,6),)*21) for i in range(31,0,-1))+((extra[0],((71,6),)*21),)
    check("outside incl early exit restored in full order",True,
          history[0].others == history[2].others == expected_history)
    check("exact pool and candidate partition",True,all(
        (o.selected,o.outside)==p for o,p in zip(opts,((names,extra),(names[:2],()),(names,extra),((),())))))
    check("structural pre_count",(33,2,33,0),tuple(o.pre_count for o in opts))
    physical = tuple((names[i//2],extra[i%2]) for i in range(62))
    check("R pairs and completeness states",True,tuple(o.legal for o in opts)==(physical,(),None,None))
    check("common structural eligibility only",(0,1,2,2),
          tuple(h.eligibility(c,r,m) for r,m in zip(c.ordered,opts)))

    def refuse(label, reason, e=evidence, f=frames, o=menus, missing=False):
        try:
            w.adapt(e,f,o)
        except ValueError as exc:
            observed = (type(exc).__name__,str(exc))
        else:
            observed = ("accepted","")
        check(label,("MissingEvidence" if missing else "ValueError",reason),observed)

    def first_frame(**field):
        return frames._replace(rows=(frames.rows[0]._replace(**field),)+frames.rows[1:])
    def first_menu(**field):
        return menus._replace(rows=(menus.rows[0]._replace(**field),)+menus.rows[1:])

    for flag in ("original_order","full_support","history_only","full_pool","axis"):
        refuse("missing "+flag,flag,e=evidence._replace(**{flag:None}),missing=True)
    refuse("other model","CELL",e=evidence._replace(cell=cell._replace(model="paper-other")))
    refuse("mixed source","BATCH",o=menus._replace(cell=cell._replace(batch="paper-alien")))
    refuse("replaceable subset","SUPPORT",f=frames._replace(rows=frames.rows[:1]))
    refuse("scene out of order","SCENE_ORDER",e=evidence._replace(
           ordered=ordered[:1]+(ordered[1]._replace(key=keys[1]._replace(recording_id="paper-0")),)+ordered[2:]))
    refuse("same size shifted menu","ORDERED_JOIN",o=first_menu(key=keys[0]._replace(window_id=keys[2].window_id)))
    refuse("foreign anchor","ORDERED_JOIN",f=first_frame(key=keys[0]._replace(anchor_us=999)))
    refuse("center is not track zero","EGO_POSITION",f=first_frame(track_index_to_predict=1))
    refuse("axis changed","AXIS",f=first_frame(seconds=grid[:-1]+(.1,)))
    refuse("unmasked extra sample","HISTORY_GRID",f=first_frame(
           s0=(ego[0]._replace(samples=ego[0].samples+((0,0,0),)),)+native))
    refuse("same-size wrong object","FULL_POOL",e=evidence._replace(
           ordered=(ordered[0]._replace(roster=roster[:-1]+("paper-other",)),)+ordered[1:]))
    refuse("slot-only source","TRACK_COVERAGE",f=first_frame(candidates=()))
    refuse("permuted candidate histories","TRACK_BINDING",f=first_frame(candidates=away[::-1]))
    refuse("wrong physical target","R_IDENTITY",
           o=first_menu(replacements=(acts[0]._replace(candidate_id=extra[1]),)+acts[1:]))
    refuse("duplicate R at same size","R_ORDER",o=first_menu(replacements=(acts[0],)+acts[:1]+acts[2:]))
    refuse("complete claim with truncated R","MENU_COVERAGE",o=first_menu(replacements=acts[:-1]))
    refuse("unverified partial promoted","MENU_COVERAGE",o=menus._replace(
           rows=menus.rows[:2]+(menus.rows[2]._replace(complete=True),)+menus.rows[3:]))
    print("RESULT: PASS",file=out,flush=True)


if __name__=="__main__":
    with (D/"records"/"accept28h.txt").open("x",encoding="utf8",newline="\n") as out:
        try:
            test()
        except BaseException:
            traceback.print_exc(file=out)
            raise
