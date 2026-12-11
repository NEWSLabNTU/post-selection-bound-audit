from pathlib import Path
import re

records = Path(__file__).resolve().parent
root = records.parent.parent
base = root / "cl732_cl731_rereview_gate_and_design_r5"
with (records/"branches.txt").open("x",encoding="utf-8") as out:
    for name in ["DESIGN_PLANTED_SIGNAL_20261128_r5.md","POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05_DRAFT_v0_3.md","GATE_CL732_CL731_CODEX_REREVIEW.md"]:
        for s in (base/name).read_text(encoding="utf-8-sig").splitlines():
            if not re.match(r"^[ADG]\d+ \| (count|output) \|",s):
                continue
            tag,kind,target,expect=s.split(" | ",3)
            path=root/target.removeprefix("T5\\")
            assert path in {base/"GATE_CL732_CL731_CODEX_REREVIEW.md",base/"DESIGN_PLANTED_SIGNAL_20261128_r5.md",root/"cl709_planted_signal_answers_gate/cost_levels_cl709_run1.txt",root/"cl730_cl729_review_gate_and_design_r4/cost_sets_cl730_run1.txt"}
            if kind=="count":
                want=int(expect)
                got=int(path.is_file())
            else:
                pattern,number=expect.removeprefix("regex ").rsplit(" | exactly ",1)
                want=int(number)
                got=sum(bool(re.search(pattern,line)) for line in path.read_text(encoding="utf-8-sig").splitlines())
            print(tag,target,"expected",want,"observed",got,file=out)
            assert got==want
    delta=1
    levels={2:1.2,4:1.6,8:1.8,16:2.0}
    print("Family 1, M=1.5, positive capture margin; minimum qualifying level:",
          min(k for k,u in levels.items() if u>max(delta,1.5)),file=out)
    for missing_max in [0.7,1.8]:
        zeros=[0.5]+[missing_max]*8
        print("Family 2, B=9, identical observed zero and U=1.6; possible M:",
              max(zeros),"recovery:",1.6>max(delta,max(zeros)),file=out)
