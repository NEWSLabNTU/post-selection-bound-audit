"""First integrated check of the synthetic path, no wrapper or dataset."""
import hashlib
import json
from pathlib import Path
import sys
from dataclasses import replace

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PINS = {
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_28h/dense_port.py": "431a1a621e7541a58da622f54a3e8ce0511584a14f58fb31dff63ab9aed36b18",
    "cl1329_keyan11/range_a04_28d_distance/history_d1.py": "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281",
    "cl1329_keyan11/range_a04_28d_distance/summary_d1.py": "98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36",
    "cl1329_keyan11/range_a04_28e/counts_e.py": "b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb",
    "cl1329_keyan11/range_a04_28h/route_h.py": "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_29l/fixture_l.py": "cb975695dc8ee27f2ec22f3ac43d78ca169ba8c8981de7e44c63ad5058dfbe6d",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_29l/dense_join_l.py": "a6ea225887df256741ddf4608cfd260a0c767355202714cef14ccc570b71b9ac",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_29l/manual_l.json": "290e65e121017be828247ca9faef5a05cce9585791ed556bac75a272ba059596"
}


def check(label, observed, expected):
    print(label, "observed="+str(observed), "expected="+str(expected), flush=True)
    if observed != expected:
        raise AssertionError(label)


def pin_files(when):
    for rel, pin in PINS.items():
        path = ROOT / rel
        check(when+" "+path.name,hashlib.sha256(path.read_bytes()).hexdigest(),pin)


def change(items, i, v):
    return items[:i]+(v,)+items[i+1:]


def reject(label, code, fn):
    try:
        fn()
    except ValueError as exc:
        check(label, str(exc), code)
    else:
        check(label, "accepted", code)


def read_bytes(x):
    check("aggregate bytes", type(x) is bytes, True)
    check("no row, key or receipt", all(z not in x for z in
          (b"toy:",b"@formal",b"@K31",b"@old",b"window_id",b"slot_ids",b"pose",
           b"superset_index",b"consumed",b"obj_trajs",b"cand_ids")),True)
    doc = json.loads(x)
    check("canonical", json.dumps(doc, sort_keys=True, separators=(",",":"),allow_nan=False).encode()==x,True)
    return doc


def run():
    import dense_join_l as join
    import fixture_l as fixtures
    import route_h as route
    import dense_port
    import summary_d1
    import counts_e
    for rel in PINS:
        path = ROOT / rel
        if path.suffix == ".py":
            check("import "+path.name, Path(sys.modules[path.stem].__file__).resolve()==path.resolve(),True)
    manual = json.loads((HERE/"manual_l.json").read_bytes())
    authority = fixtures.independent()
    rows = fixtures.sample()
    proof = fixtures.PROOF
    connect = join.connect
    check("hand native", [x.window_id[4:] for x in rows]==manual["order_native"],True)
    # Observe only three function returns on this local synthetic call. No replacement
    # of functions, no inspection of other frames, no window data in the transcript.
    trace = []
    def observe(frame, event, result):
        if event != "return":
            return
        if frame.f_code is dense_port.adapt.__code__:
            trace.append(("port",result))
        elif frame.f_code is summary_d1.report.__code__:
            trace.append(("base",result))
        elif frame.f_code is counts_e.increment.__code__:
            x = frame.f_locals
            trace.append(("counts",(x["base"],x["c"],x["history"],x["menus"])))
    check("local observer initially absent",sys.getprofile() is None,True)
    sys.setprofile(observe)
    try:
        original = connect(proof,authority,rows)
    finally:
        sys.setprofile(None)
    check("one port, base, increment", [k for k,_ in trace], ["port","base","counts"])
    ready, base, received = (x for _,x in trace)
    check("same objects", all(a is b for a,b in zip((base,)+ready.common(),received)),True)
    for label,seq in (("order_evaluated",[x.key[4:] for x in ready.positions]),
                      ("index_evaluated",[x.superset_index for x in ready.positions]),
                      ("native_evaluated",[x.native for x in ready.positions]),
                      ("lexical_evaluated",[x.lexical for x in ready.positions]),
                      ("pool_evaluated",[x.pre_count for x in ready.menus])):
        check(label,seq==manual[label],True)
    check("history and evaluation agree", [w.key[4:] for w in ready.history]==manual["order_evaluated"],True)
    doc = read_bytes(original)
    new = doc["new"]
    check("all fields", len(new), manual["catalog"])
    check("no prior", (doc["reuse"],doc["pending"],doc["gaps"]),([],{},[]))
    check("missing scalar only",doc["absent_windows"],{"anchor_mps":1,"qualification":0})
    check("support", [new[k+".n"] for k in ("all","all_eligible","near","near_eligible")],manual["supports"])
    check("pool status",new["all.pool_x_status"],manual["all_status"])
    check("method",doc["axes"]["distance_definition"],{
        "unit":"m","cross_dataset_comparable":False,"nearest_last":"paired_centres_anchor_only",
        "nearest_min":"paired_centres_history_including_anchor"})
    for key,expected in manual["distances"].items():
        p,name = key.split(".")
        m = new[p+".metrics."+name]
        check(key,[m["valid"],m["missing"],m["q"][4],m["threshold_n"]],expected)
    check("separate distance denominators",
          [new["all.metrics."+key]["threshold_share"][0] for key in ("nearest_last","nearest_min")],[1/6,3/7])
    check("no acceleration sample",new["all.metrics.long_peak"]["q"],[None]*9)
    check("no substituted acceleration",new["all.metrics.long_peak"]["missing"],8)
    for group,hand in (("all","all_speed"),("all_eligible","eligible_speed")):
        m = new[group+".metrics.speed"]
        check(group+" bins",m["speed_bins_n"]+[m["missing"]],manual[hand])
    for band,expected in manual["counts"].items():
        vectors = [new["count."+band+"."+s] for s in ("all","eligible","no","unknown")]
        check("four vectors "+band,vectors,expected)
    comp = new["by_womd_count.le14.all.metrics.speed.valid+q+speed_bins_share"]
    check("unsplit duplicate excluded",sorted(comp),["q","speed_bins_share","valid"])
    check("coarse valid denominator",[comp["valid"],comp["speed_bins_share"]],[1,[1.,0.,0.]])
    routes = route.catalog(join.SCOPE)
    def previous(key, receipt=True):
        (source,path), (_,definition,_) = next((k,v) for k,v in routes.items() if v[0]==key)
        return route.Offer(join.SCOPE,source,path,definition,"@old_"+str(list(routes).index((source,path))),receipt,proof)
    old = tuple(previous(k) for k in manual["prior"])
    wait = previous(manual["outstanding"],False)
    prior = read_bytes(connect(proof,authority,rows,old+(old[1],wait)))
    check("independent receipts once",prior["reuse"],sorted(manual["prior"]))
    check("no receipt not sent",prior["pending"],{manual["outstanding"]:["independent-receipt"]})
    expected = {k:v for k,v in new.items() if k not in manual["prior"] and k!=manual["outstanding"]}
    check("difference only",prior["new"]==expected,True)
    check("coarse speed metadata kept","by_womd_count.gt31.eligible.metrics.speed.valid+q+speed_bins_share" in prior["new"],True)
    # Complete prior receipts: no new common reduction and no serialization of inputs.
    trace.clear()
    all_prior = tuple(previous(key) for key in new)
    sys.setprofile(observe)
    try:
        done = connect(proof,authority,rows,all_prior)
    finally:
        sys.setprofile(None)
    covered = read_bytes(done)
    check("no repeated reduction",[k for k,_ in trace],["port"])
    check("all reusable",(len(covered["reuse"]),covered["new"]),(manual["catalog"],{}))
    # One missing menu is never reported as known empty and never zeros the eligible bundle.
    partial = change(rows,6,rows[6]._replace(swaps=None))
    part = read_bytes(connect(proof,authority,partial,old))
    check("one unknown",part["absent_windows"]["qualification"],1)
    check("only certified statuses",part["observed_status_only"],manual["partial_status"])
    check("eligible held",part["pending"]["all_eligible.n"],["legal_basis"])
    check("prior eligible held","count.gt31.eligible" in part["pending"] and
          "count.gt31.eligible" not in part["reuse"],True)
    check("parent support preserved",part["new"]["count.gt31.all"],manual["counts"]["gt31"][0])
    check("qualification-independent reuse",sorted(part["reuse"]),sorted(k for k in manual["prior"] if not k.endswith(".eligible")))
    without_speed = tuple(x._replace(past=dict(x.past,speed=None)) for x in rows)
    no_speed = read_bytes(connect(replace(proof,anchor_source=False),authority,without_speed))
    check("missing source, no near zero",no_speed["pending"]["near.n"],["anchor_source"])
    check("count pending",no_speed["pending"]["count.le14.all"],["anchor_source"])
    check("histories retained",no_speed["new"]["all.metrics.nearest_min"]==new["all.metrics.nearest_min"],True)
    check("all speeds unproved",no_speed["absent_windows"]["anchor_mps"],8)
    for gap in ("ordered","full_pool","history_only","all_windows","main_view"):
        check("absent "+gap,read_bytes(connect(replace(proof,**{gap:False}),None,None,old)),
              {"state":"no-input","gaps":[gap]})
    print("POSITIVE AND GAP CHECKS PASS",flush=True)

    def bad_row(label, why, item):
        reject(label,why,lambda:connect(proof,authority,change(rows,0,item)))
    first = rows[0]
    def past(**kw):
        return first._replace(past=dict(first.past,**kw))
    def tensor(**kw):
        return past(history=dict(first.past["history"],**kw))
    reject("same set wrong native","origin_identity",lambda:connect(proof,authority,rows[::-1]))
    reject("missing physical window","original",lambda:connect(proof,authority,rows[:-1]))
    wrong = change(authority.evaluated,0,("toy:A",12,1))
    reject("misbound lexical","evaluation",lambda:connect(proof,authority._replace(evaluated=wrong),rows))
    bad_row("self included","pre-count",past(N=33))
    bad_row("outside truncated","pre-count",past(N=31))
    bad_row("same shape foreign window","past-binding",past(id=rows[1].window_id))
    bad_row("foreign witness","witness-binding",first._replace(swaps=first.swaps._replace(batch="toy:other")))
    bad_row("incomplete physical R","coverage",first._replace(swaps=first.swaps._replace(pairs=first.swaps.pairs[:-1])))
    bad_row("R order","R-order",first._replace(swaps=first.swaps._replace(pairs=first.swaps.pairs[::-1])))
    bad_row("no outside history","axis",tensor(cand_obj_trajs=()))
    bad_row("unapproved column","past-fields",tensor(future=None))
    bad_row("foreign history","history_only",past(origin="toy:mixed"))
    cand = first.past["history"]["cand_obj_trajs"][0]
    bad_row("future time","time-grid",tensor(cand_obj_trajs=(change(cand,20,change(cand[20],32,1.)),)))
    bad_row("extra channel","projected-only",tensor(cand_obj_trajs=(change(cand,20,change(cand[20],8,0.)),)))
    reject("source absent but speed supplied","unproved-speed",lambda:connect(replace(proof,anchor_source=False),authority,rows))
    reject("same shape prior wrong view","scope",lambda:connect(proof,authority,rows,
           (replace(old[0],scope=replace(join.SCOPE,view="F0")),)))
    reject("changed pool","scope",lambda:connect(proof,authority,rows,
           (replace(old[0],scope=replace(join.SCOPE,pool="@smaller")),)))
    reject("changed definition","definition",lambda:connect(proof,authority,rows,
           (replace(old[3],definition="fixed_origin"),)))
    reject("conflicting receipts","conflicting-fields",lambda:connect(proof,authority,rows,
           old+(replace(old[0],binding="@other"),)))
    reject("different model route","route",lambda:connect(proof,authority,rows,
           (replace(old[1],source="A32"),)))
    print("SINGLE-FAULTS PASS",flush=True)


if __name__ == "__main__":
    pin_files("before")
    try:
        for directory in dict.fromkeys(str((ROOT / n).parent) for n in PINS if n.endswith(".py")):
            sys.path.insert(0,directory)
        run()
    finally:
        pin_files("after")
    print("SYNTHETIC JOIN PASS",flush=True)
