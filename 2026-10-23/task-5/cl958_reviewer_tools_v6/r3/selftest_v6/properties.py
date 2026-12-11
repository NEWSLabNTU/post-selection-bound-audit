from common import *
import shutil

D = WORK/"properties"
def test_gate(label, body, claims, prefix=None, name="note.md", kind="supplement", action="none"):
    f = write(D/label,name,draft(body,claims,kind,action))
    code, obs = gate(f,label)
    eq(label+" exit", code, int(bool(prefix)))
    if prefix:
        eq(label+" refusal type",any(x.startswith(prefix) for x in obs),True)
    return f

def a5():
    source = write(D,"values.txt","x=-0.01878722\nlo=0.11092149\nhi=1.78063847\nshare=0.607\ninteger=2\nowner: 同意补充。\n")
    path = rel(source)
    def val(tag,line,digit,direction,scope="single",scale="1"):
        return fr"{tag} | value | {path} | {line} | =([-0-9.]+) | {digit} | {direction} | {scope} | {scale}"
    for label,line,direction,good,bad,scale in [
        ("negative",1,"point","−0.019","零","1"),("lower",2,"lower","0.110","0.111","1"),
        ("upper",3,"upper","1.781","1.780","1"),("exact",5,"exact","2","3","1"),
        ("percent",4,"point","60.7%","60.8%","100")]:
        for value in (good,bad):
            test_gate("a5_"+label+("_ok" if value==good else "_bad"),
                      "点值为"+value+" [C01]。",[val("C01",line,value,direction,scale=scale)],
                      None if value==good else "P1")
    test_gate("a5_kind_ok","说明。",[],name="REGISTRATION.md")
    test_gate("a5_kind_bad","说明。",[],"P0",name="REGISTRATION.md",kind=None)
    test_gate("a5_nonvalue_ok","门槛取 1.25 [N01]。",["N01 | nonvalue | 1.25 | 此处提出待讨论的门槛"])
    test_gate("a5_nonvalue_bad","门槛取 1.25。",["N01 | nonvalue | 1.25 | 此处提出待讨论的门槛"],"P2")
    ruling = f'C01 | ruling | {path} | 6 | contains "同意补充"'
    for q in ("同意补充。","同意发布。"):
        test_gate("a5_quote_"+("ok" if "补充" in q else "bad"),f"负责人说“{q}” [C01]。",[ruling],
                  None if "补充" in q else "P3")
    for scope in ("single","pooled"):
        test_gate("a5_scope_"+scope,"2 等于 2 [C01][C02]。",
                  [val("C01",5,"2","exact"),val("C02",5,"2","exact",scope)],None if scope=="single" else "P4")
    for key,pr,claims in (("ok","75%",True),("wrong","65%",True),("absent","75%",False)):
        ext = ["C01 | sealed | "+"7"*64+" | 0.75"] if claims else []
        test_gate("a5_probability_"+key,"建议冻结，概率 "+pr+" [N01]。",
                  [f"N01 | nonvalue | {pr} | 作者的冻结判断概率",*ext],None if key=="ok" else "P5",kind="freeze-request")
    for action in ("push","freeze"):
        walk, ev = [write(D/action, p+".md","artifact\n") for p in ("WALK_example","EVIDENCE_example")]
        bindings = [f"C01 | sha | {rel(walk)} | {sha(walk)}", f"C02 | sha | {rel(ev)} | {sha(ev)}"]
        ex = [f"C03 | exec | {rel(V6)} | {sha(V6)}"] if action=="push" else []
        for k, available in (("ok",bindings),("missingwalk",bindings[1:]),("missingevidence",bindings[:1])):
            test_gate("a5_"+action+k,"工作记录。",[*available,*ex],None if k=="ok" else "P9",kind=None,action=action)

def a7():
    raw = write(D,"output.txt","published\n")
    spec = write(D,"SPEC_fixture.md","fixed\n")
    claims = [f"C99 | exec | {rel(V6)} | {sha(V6)}","C01 | plan | P-example",
              f"C02 | output | {rel(raw)} | regex ^published$ | exactly 1",
              f'C03 | line | {rel(spec)} | 1 | contains "fixed"',
              f"C04 | sha | {rel(raw)} | {sha(raw)}",f'C05 | line | {rel(raw)} | 1 | contains "published"',
              "N01 | nocode | 条件说明"]
    for tag in ("C01","C02","C03","C04","C05","N01"):
        test_gate("a7_expect_"+tag,"应为 5 ["+tag+"]。",claims,
                  "P10" if tag in ("C04","C05","N01") else None,kind=None,action="run")
    for k,sentence,refusal in [
        ("plan","这个变体必须失败 [C01]。",None),("note","这个变体必须失败 [N01]。","P11"),
        ("missinggov","补充文本写明这个变体应失败 [C01]。","P11"),("gov","规格规定这个变体应失败 [C01][C03]。",None)]:
        test_gate("a7_failure_"+k,sentence,claims,refusal,kind=None,action="approve")
    test_gate("a7_launch","应为 5 [C04]。",claims[0:1]+claims[4:5],kind=None,action="launch")
    for fn,expected,msg in (("identity_check",1,"check did not fail"),("reference_check",0,"check failed")):
        code,raw = run(HERE/"mutation_probe.py",[HERE/"probe_example.py","production","doubled",fn,"--value","0"],"a7_"+fn)
        eq(fn+" exit",code,expected)
        eq(fn+" message",raw.splitlines()[-1],msg)

def entries():
    engine = HERE/"gate_all.py"
    for key,good in (("ok",True),("bad",False)):
        access = FENCE+"access\nREAD | pc | T5\\docs\nFORBID | pc | T5\\"+("other" if good else "docs")+"\n"+FENCE
        f = write(D/("access_"+key),"gate.md",draft(access,[f"C01 | exec | {rel(V6)} | {sha(V6)}"],action="run"))
        code,raw = run(engine,[f,"--t5",ROOT,"--expect-sha",sha(f)],"a5_access_"+key)
        eq("access "+key, code, 0 if good else 1)
        eq("commit receipt "+key, bool(list(f.parent.glob("CLAIMS_*.txt"))),good)
        if not good:
            eq("access refusal rule first",raw.splitlines()[0].startswith("ACCESS — "),True)
            eq("superseded did not run","SUMMARY bound=" in raw,False)
    defect = BOUND["C14"].read_text(encoding="utf-8")
    def known(tag):
        m = re.search(fr"(?m)^{tag} \| sha \| T5\\([^|]+?) \| ([a-f0-9]{{64}})$",defect)
        return ROOT/m[1],m[2]
    (frozen,fs),(candidate,cs),(receipt,_),(push,_) = map(known,["C01","C05","C06","C07"])
    directory = D/"frozen_inputs"
    directory.mkdir()
    c,r,p = [Path(shutil.copy2(x,directory)) for x in (candidate,receipt,push)]
    for key in ("ok","byte","dir"):
        container = D/("frozen_"+key)
        container.mkdir()
        f = Path(shutil.copy2(frozen,container))
        if key=="byte":
            b = f.read_bytes()
            f.write_bytes(b[:-1]+bytes([b[-1]^1]))
        argv = [f,"--expect-sha",fs,"--candidate",c,"--candidate-sha",cs,"--candidate-receipt",r,
                "--push-report",p,"--frozen-start",6,"--candidate-start",2,"--receipt-dir",
                container if key=="dir" else D/("receipts_"+key)]
        code,raw = run(engine,argv,"a5_frozen_"+key)
        eq("P7 "+key,code,0 if key=="ok" else 1)
        eq("frozen directory names", [x.name for x in container.iterdir()],[f.name])
        if key!="ok":
            eq("P7 diagnostic "+key,"P7 —" in raw,True)
    root = D/"allocation"
    root.mkdir()
    (root/"cl062_existing").mkdir()
    new = HERE/"new_folder.py"
    for key,args,status in [("ok",["--number","63","normal"],0),("protected",["truth_demo"],1),
                            ("occupied",["--number","63","other"],1)]:
        code,raw = run(new,["--root",root,*args],"a5_folder_"+key)
        eq("P8 "+key,code,status)
        eq("P8 no sibling listing", "existing" in raw,False)
    code,raw = run(new,["--root",ROOT,"--next"],"a5_real_number")
    eq("real allocation query exit",code,0)
    eq("real allocation query output",bool(re.fullmatch(r"\d+\n",raw)),True)

