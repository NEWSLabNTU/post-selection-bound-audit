"""Rebind two literal filenames; never import or run the checker."""
from intake_b import checked,eq,receipt,bound,paths,t5,here
from pathlib import Path
from difflib import unified_diff
from hashlib import sha256
import sys

pins={
9: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\intake_b.py","7439084ec04ea9ba8ff0c6ba89b6268ec2b555a3789702e513f2c6bf4db549ec"],
57: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\identity_b.py","66e748e548d726d3bd194eaaad6e273580375c60ac0969ba8cb309c05745c9e7"],
59: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\PLAN_ORIGIN_29B.md","6850e65044f97e129a17c469b3388ee66e7896f15b41f204fcf09d28e21394fb"],
60: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\CLAIMS_PLAN_ORIGIN_29B.txt","ae4a528aa585ad406380fa7e217d9d26348a5d3c8cd3a594d295b6b24360dd1c"],
61: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\gate_plan_b.txt","5044842ecdb13a0db75284f6fba6ab5a3a399b6ff9243c5b34d44eeb16052da1"],
65: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\PLAN_ORIGIN_29B_r2.md","e0adbdc868ca0f9f793124a8850f1ffba5d5880ab3a3d3968f79b2b09f163b56"],
68: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\CLAIMS_PLAN_ORIGIN_29B_r2.txt","bdf58b35693734f772c668f84fbf68b7a6e90420317c978d73f61be66868ec1d"],
69: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\gate_plan_b_r2.txt","90926c6d99d14b5e8138bccd341c594e2679676c275d94868d259c7a6499c90b"],
70: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\reason_b.txt","ffeb91093a018e8a296710054ee05c27c74703b912854d4fab0356a73d1b8bcf"],
}

def verified(i):
    p,h=pins[i]
    return checked(t5/p,h)

def fresh(p,b):
    eq('fresh '+p.name,p.exists(),False)
    with p.open('xb') as f:
        eq(p.name+' bytes',f.write(b),len(b))
    checked(p,sha256(b).hexdigest())

if __name__=='__main__':
    me=sys.argv[1]
    checked(Path(__file__),me)
    receipt(bound(2),paths[1][1])
    bound(1)
    bound(3)
    verified(9)
    why=verified(70).decode('utf-8')
    print('Prior scope',why.splitlines()[0])
    for i in (59,60,61,69):verified(i)
    receipt(verified(68),pins[65][1])
    verified(65)
    original=verified(57)
    lines=original.decode('utf-8').splitlines(True)
    answer=lines[:]
    changes={168:("CLAIMS_PLAN_ORIGIN_29B.txt","CLAIMS_PLAN_ORIGIN_29B_r2.txt"),
             169:("PLAN_ORIGIN_29B.md","PLAN_ORIGIN_29B_r2.md")}
    for n,(old,new) in changes.items():
        eq(f'L{n} original',lines[n-1].count(old),1)
        answer[n-1]=lines[n-1].replace(old,new)
    eq('line delta',[i for i,(a,b) in enumerate(zip(lines,answer),1) if a!=b],[168,169])
    result=''.join(answer).encode('utf-8')
    restored=result
    for old,new in changes.values():
        restored=restored.replace(new.encode(),old.encode())
    eq('reversed bytes',restored==original,True)
    diff=''.join(unified_diff(lines,answer,fromfile='identity_b.py',tofile='confirm_b.py',n=2))
    print(diff)
    fresh(here/'records'/'reader_b.diff',diff.encode('utf-8'))
    fresh(here/'confirm_b.py',result)
    verified(57)
    checked(Path(__file__),me)
    print('READER BINDING ONLY')
