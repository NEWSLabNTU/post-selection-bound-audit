"""Fixed local one-pass checks. Test cases are hand-authored symbols, not approvals."""
import hashlib, sys, traceback, types
from pathlib import Path
from dataclasses import replace as change
W = Path(__file__).resolve().parent
SELF = Path(__file__).resolve()
CODE = W / 'nm10_i.py'
PLAN = W / 'PLAN_NM10_28I_r2.md'
PROOF = W / 'CLAIMS_PLAN_NM10_28I_r2.txt'
PINS = ((SELF, sys.argv[1]), (CODE, '0fb5976966db20030a2953913e57f3eb509f3f88ba02766249d66f6db61470b9'),
        (PLAN, sys.argv[2]), (PROOF, sys.argv[3]))
def sha(b):
    return hashlib.sha256(b).hexdigest()


def checks(out):
    def eq(label, value, expected):
        print(label, "observed", repr(value), "expected", repr(expected), file=out, flush=True)
        if value != expected:
            raise AssertionError(label)

    def originals():
        raw = {}
        for p, wanted in PINS:
            raw[p] = p.read_bytes()
            eq(p.name, sha(raw[p]), wanted)
        receipt = raw[PROOF].decode('utf-8-sig').splitlines()
        eq("receipt/final", receipt[-1], "RESULT: PASS")
        eq("receipt/plan", [t for t in receipt if t.startswith("draft sha256 after fill:")],
           ["draft sha256 after fill: " + sys.argv[2]])
        return raw[CODE]

    raw = originals()
    m = types.ModuleType('pc_only_nm10')
    sys.modules[m.__name__] = m
    exec(compile(raw, str(CODE), 'exec'), m.__dict__)
    # Pure symbols A-D. The lengths for 07/08 intentionally differ to expose a copied 06 layout.
    def fixture(seed, use):
        def tag(k):
            return "toy." + seed + "." + k
        s = m.Scope("MTR/nuPlan/dev",seed,tag("batch"),tag("weights"),"toy.input",
                    "toy.view","toy.original.order","toy.draw.rank",tag("baseline"))
        main = m.Main(seed, s.main_reference, (tag("main.order"),tag("cert"),tag("main.score"),tag("diag")))
        zeros = (m.Item("x","N2","ZERO","toy.x"), m.Item("y","N1","ZERO","toy.y"))
        selectable = (m.Item("a","N1","POS","toy.a"), m.Item("b","N1b","POS","toy.b"),
                      m.Item("c","N2","POS","toy.c"), m.Item("d","N1","POS","toy.d"))
        positive = selectable[:{"06":4,"07":1,"08":2}[seed]]
        inv = zeros + positive
        uses = ("noise_score","noise_impact")
        reg = m.Register(s,tag("reg"),True,uses,inv)
        order = m.Order(s,reg.key,"noise_production",tag("order"),inv)
        members = tuple(m.Member(s,i,"noise",tag("source."+i.name),True,True) for i in inv)
        p = m.Production(s,order.key,"noise_readback",tag("prod"),True,True,members)
        gates = (m.Gate(s,p.key,"x",tag("source.x"),"V",True),
                 m.Gate(s,p.key,"y",tag("source.y"),"R",True))
        ids = tuple(tag("source."+k) for k in {"06":"abcd","07":"a","08":"ab"}[seed])
        permit = m.Permit(s,reg.key,p.key,"noise_only",tag("permit"),uses,ids)
        d = m.Delivery(s,permit.key,p.key,"noise_scores",tag("receipt"),(use,),ids,True)
        return dict(seed=seed,use=use,reg=reg,main=main,order=order,production=p,
                    gates=gates,permit=permit,delivery=d)

    observed = {}
    def case(label, row, expected):
        if label in observed:
            raise AssertionError("repeated fixture")
        observed[label] = expected
        old = repr(row)
        v = m.review_nm10(**row)
        eq(label,(v.code,v.may_execute is False,repr(row)==old),(expected,True,True))
    for seed in ("07","08","06"):
        for use in ("noise_impact","noise_score"):
            case("P1/"+seed+"/"+use,fixture(seed,use),"STRUCTURE_ONLY")
    a = fixture("06","noise_impact")
    reg,main,o,p,g,auth,d = (a[x] for x in ("reg","main","order","production","gates","permit","delivery"))
    s = reg.scope
    def bad(name, expect, field, value):
        if repr(a[field]) == repr(value):
            raise AssertionError("unchanged fixture "+name)
        case(name,{**a,field:value},expect)
    def member(name,expect,k,**kw):
        parts = list(p.members)
        parts[k] = change(parts[k],**kw)
        bad(name,expect,'production',change(p,members=tuple(parts)))
    def gate(name,expect,k,**kw):
        gs=list(g)
        gs[k]=change(gs[k],**kw)
        bad(name,expect,'gates',tuple(gs))

    bad("P1/seed","BAD_SCOPE","seed","07")
    bad("P1/other_domain","BAD_SCOPE","reg",change(reg,scope=change(s,domain="unrelated")))
    bad("P1/no_reg","PENDING_REGISTER","reg",None)
    bad("P1/unknown","PENDING_APPLICABILITY","reg",change(reg,applicable=None))
    bad("P1/outside","OUTSIDE_REGISTER","reg",change(reg,applicable=False))
    bad("P1/registered_score_only","BAD_USE","reg",change(reg,uses=("noise_score",)))
    bad("P1/lost_positive_06","BAD_06_SCOPE","reg",change(reg,inventory=reg.inventory[:-1]))
    bad("P1/duplicate_item","BAD_INVENTORY","reg",change(reg,inventory=reg.inventory[:-1]+(reg.inventory[0],)))
    bad("P2/no_order","PENDING_ORDER","order",None)
    bad("P2/noise_order_mislabeled","BAD_ORDER","order",change(o,kind="main_production"))
    bad("P2/register","BAD_ORDER","order",change(o,register="toy.wrong"))
    bad("P2/unlisted","BAD_ORDER","order",change(o,inventory=o.inventory[:-1]))
    bad("P2/no_terminal","PENDING_PRODUCTION","production",None)
    bad("P2/wrong_order","BAD_PRODUCTION","production",change(p,order="toy.other.order"))
    bad("P2/ordinary_receipt","BAD_PRODUCTION","production",change(p,kind="main"))
    bad("P2/exit_unknown","PENDING_EXIT","production",change(p,exit_ok=None))
    bad("P2/exit_failed","STOP_EXIT","production",change(p,exit_ok=False))
    bad("P2/unaccepted","STOP_READBACK","production",change(p,accepted=False))
    for k in ("seed","batch","weights","inputs","view","window_order","noise_rank","main_reference"):
        member("P3/"+k,"BAD_COVERAGE",2,scope=change(s,**{k:"08" if k=="seed" else "toy.other"}))
    member("P3/support","BAD_COVERAGE",2,item=change(p.members[2].item,coverage="toy.subset"))
    member("P3/alternative","BAD_COVERAGE",2,item=change(p.members[2].item,family="N2"))
    member("P3/certificate","BAD_COVERAGE",2,source="certificate")
    member("P3/repeated_item","BAD_COVERAGE",3,item=p.members[2].item)
    member("P3/no_readback","PENDING_MEMBER_READBACK",1,readback=None)
    member("P3/partial","STOP_COMPLETE",2,complete=False)
    bad("P3/lost","BAD_COVERAGE","production",change(p,members=p.members[:-1]))
    case("P3/arrival_not_draw_order",{**a,'production':change(p,members=p.members[::-1])},"STRUCTURE_ONLY")
    bad("P4/no_gates","PENDING_ZERO","gates",None)
    bad("P4/missing_R","PENDING_ZERO","gates",g[:1])
    gate("P4/V_is_not_R","BAD_ZERO",0,rule="R")
    gate("P4/R_is_not_V","BAD_ZERO",1,rule="V")
    gate("P4/wrong_origin","BAD_ZERO",0,evidence=p.members[1].evidence)
    gate("P4/wrong_parent","BAD_ZERO",1,production="toy.other")
    gate("P4/wrong_seed","BAD_ZERO",1,scope=change(s,seed="08"))
    gate("P4/integer_is_not_pass","BAD_ZERO",1,passed=1)
    gate("P4/unknown","PENDING_ZERO",0,passed=None)
    gate("P4/fail_V","STOP_ZERO",0,passed=False)
    gate("P4/fail_R","STOP_ZERO",1,passed=False)
    bad("P5/no_main_boundary","PENDING_MAIN_BOUNDARY","main",None)
    bad("P5/wrong_main","BAD_MAIN_BOUNDARY","main",change(main,reference="toy.wrong"))
    bad("P5/main_order","NOT_SEPARATE","order",change(o,key=main.reserved[0]))
    bad("P5/main_ledger","NOT_SEPARATE","production",change(p,key=main.reference))
    member("P5/cert_id","NOT_SEPARATE",0,evidence=main.reserved[1])
    member("P5/alias","NOT_SEPARATE",3,evidence=p.members[2].evidence)
    bad("P5/ordinary_permit","NOT_SEPARATE","permit",change(auth,key=main.reserved[2]))
    bad("P5/permit_reuses_order","NOT_SEPARATE","permit",change(auth,key=o.key))
    bad("P5/diag","NOT_SEPARATE","delivery",change(d,key=main.reserved[3]))
    bad("P6/no_authority","PENDING_NOISE_PERMIT","permit",None)
    bad("P6/ordinary","BAD_PERMIT","permit",change(auth,kind="main_score"))
    bad("P6/score_only","BAD_PERMIT","permit",change(auth,uses=("noise_score",)))
    bad("P6/fake_batch","BAD_PERMIT","permit",change(auth,scope=change(s,batch="toy.other")))
    bad("P6/lost_positive","BAD_PERMIT","permit",change(auth,positive=auth.positive[1:]))
    bad("P6/without_receipt","PENDING_SCORE_RECEIPT","delivery",None)
    bad("P6/false_receipt","STOP_SCORE_RECEIPT","delivery",change(d,accepted=False))
    bad("P6/other_purpose","BAD_DELIVERY","delivery",change(d,uses=("noise_score",)))
    bad("P6/other_seed","BAD_DELIVERY","delivery",change(d,scope=change(s,seed="07")))
    bad("P6/other_permit","BAD_DELIVERY","delivery",change(d,permit="toy.other"))
    bad("P6/other_production","BAD_DELIVERY","delivery",change(d,production="toy.other"))
    bad("P6/item_order","BAD_DELIVERY","delivery",change(d,positive=d.positive[::-1]))
    bad("P6/mixed_receipt","BAD_DELIVERY","delivery",change(d,kind="main_scores"))
    for seed in ("07","08"):
        t=fixture(seed,"noise_score")
        case("P2/no_production_"+seed,{**t,'production':None},"PENDING_PRODUCTION")
        case("P4/no_gate_"+seed,{**t,'gates':t["gates"][:1]},"PENDING_ZERO")
        case("P6/no_permit_"+seed,{**t,'permit':None},"PENDING_NOISE_PERMIT")
        case("P6/stale_seed_"+seed,{**t,"delivery":change(t["delivery"],scope=change(t["delivery"].scope,seed="06"))},"BAD_DELIVERY")
    eq('property groups',sorted({k[:2] for k in observed}),['P1','P2','P3','P4','P5','P6'])
    eq('complete symbolic examples',sum(x=='STRUCTURE_ONLY' for x in observed.values()),7)
    originals()
    print('total',len(observed),'non-accepting',sum(x!='STRUCTURE_ONLY' for x in observed.values()),
          'PC-only no execution authority',file=out)
    print("RESULT: PASS",file=out)

with (W/'records/accept_i.txt').open('x',encoding='utf-8') as out:
    try:
        checks(out)
    except Exception:
        traceback.print_exc(file=out)
        raise
print("NM N10 synthetic receipt checks passed")
