"""One synthetic 28I acceptance. No imports of production code."""
from pathlib import Path
from hashlib import sha256
from dataclasses import replace
from copy import deepcopy
from datetime import datetime
import json,sys
from start_i import bind,base,root,eq

def freeze(when):
    eq("checker "+when,sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
    for file,h in [["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_28I.md","545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7"],["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_28I.txt","6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c"],["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py","527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"],["cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py","409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\segments.py","2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\reduce_remaining28.py","c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\peer28.py","64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\start_i.py","a7940ff211867e9ab80cbda2d4ef59bd5013df1ea2ce4d177e8e68e5480de8dc"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\paired_i.py","573e4591ced867284b1486d092a7858f6310aa55bc5e148de96e20ecefd40ad4"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\manual_i.py","33293410c491963eb8755889d01d9061af1015bbdf3ed10c4bd46db304dae7fb"]]:
        bind(root/file,h)
    lines=bind(base/"PLAN_PAIRING_28I.md",sys.argv[2])
    receipt=bind(base/"CLAIMS_PLAN_PAIRING_28I.txt",sys.argv[3])
    eq("gate "+when,receipt[-1],"RESULT: PASS")
    eq("draft "+when,[t for t in receipt if t.startswith("draft sha256 after fill:")],
       ["draft sha256 after fill: "+sys.argv[2]])
    eq("plan rows "+when,[t.split("|")[1] for t in lines if t.startswith("|I")],
       ["I"+str(i) for i in range(1,9)])

def positive(tag,one=False,empty=False):
    p,rs,d=manual_i.inputs(P.Partition,P.Record,one,empty)
    want=manual_i.expected(one,empty)
    got=P.reduce_selected(p,rs,d)
    eq(tag+" keys",sorted(got),sorted(want))
    for name in sorted(want):
        if name=="folds":
            for seed in sorted(want[name]):
                for f in "01234":
                    eq(tag+" "+seed+" F"+f,got[name][seed][f],want[name][seed][f])
        elif name=="stationary":
            for k in sorted(want[name]):
                for row in ("groups","I","R","full_D"):
                    eq(tag+" "+k+" "+row,got[name][k][row],want[name][k][row])
        else:
            for k in sorted(want[name]):
                eq(tag+" "+name+" "+k,got[name][k],want[name][k])
    eq(tag+" exact wire",P.reconcile(got,want),True)
    return p,rs,d,got,want

def refuse(tag,fn,why="review-values"):
    try:
        fn()
        actual="ACCEPTED"
    except P.Mismatch as err:
        actual=str(err)
    eq(tag,actual,why)
    codes.append(tag)

def change(tag,reference,hand,path,value):
    bad=deepcopy(hand)
    item=bad
    for token in path[:-1]:
        item=item[token]
    eq(tag+" single value differs",item[path[-1]]!=value,True)
    item[path[-1]]=value
    refuse(tag,lambda:P.reconcile(reference,bad))

print("PC synthetic only",datetime.now().astimezone().isoformat())
freeze("before")
import manual_i
import paired_i as P
import numpy as np
print("runtime",sys.version,np.__version__,"inputs are fixed arrays, no RNG")
codes=[]
p,rs,d,ref,hand=positive("joint")
pre=positive("single",one=True)
zero=positive("empty_draw",empty=True)
change("I1",ref,hand,("stationary","P10","groups","low","contribution"),4/3)
change("I2a",ref,hand,("stationary","near_stationary","I","A95",0),-2/3-3/7)
change("I2b",pre[3],pre[4],("stationary","near_stationary","R","point"),2/10)
change("I3",ref,hand,("middle_high","v3_v6","contribution_full_mm"),-2/3)
change("I4a",ref,hand,("fallback","own","minus_N6_fill","A95",1),9/6)
change("I4b",ref,hand,("fallback","all","minus_CG","n"),6)
other=deepcopy(rs)
other[0].bits["S|F0"][1]=False
refuse("I5",lambda:P.reconcile(P.reduce_selected(p,other,d),hand))
change("I6a",ref,hand,("folds","20261007","1","n_U"),1)
change("I6b",ref,hand,("folds","20261006","0","sum_C_F0_O_mm"),3.)
change("I6c",ref,hand,("folds","20261008","1","sum_C_F0_U_mm"),0.)
change("I6d",ref,hand,("folds","20261008","3","n_O"),0)
change("I7",zero[3],zero[4],("fallback","own","minus_S","A95"),[0.,0.])
wrong=(replace(rs[0],order=tuple(reversed(p.order))),*rs[1:])
refuse("I8",lambda:P.reduce_selected(p,wrong,d),"order")
eq("negative count",len(codes),13)
freeze("after")
print("PASS synthetic projections=3 properties=8 single-change=13")
