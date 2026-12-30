"""29B. Preserve the first refusal. Amend the two documentary citations only."""
from intake_b import bound,checked,eq,receipt,paths,t5,here
from pathlib import Path
from hashlib import sha256
from difflib import unified_diff
import sys

items={
9: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\intake_b.py","7439084ec04ea9ba8ff0c6ba89b6268ec2b555a3789702e513f2c6bf4db549ec"],
56: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\doc_b.py","b4784d393adca07c1ecdee1a1e1b3f359446f93234a98b9f7cb339ffe1a2f376"],
57: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\identity_b.py","66e748e548d726d3bd194eaaad6e273580375c60ac0969ba8cb309c05745c9e7"],
58: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\intake_b.txt","c6fff0d98f52ea47fbd867187f79e5ab39ff6077487203ec72b5c96350c6a4fa"],
59: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\PLAN_ORIGIN_29B.md","6850e65044f97e129a17c469b3388ee66e7896f15b41f204fcf09d28e21394fb"],
60: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\CLAIMS_PLAN_ORIGIN_29B.txt","ae4a528aa585ad406380fa7e217d9d26348a5d3c8cd3a594d295b6b24360dd1c"],
61: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\gate_plan_b.txt","5044842ecdb13a0db75284f6fba6ab5a3a399b6ff9243c5b34d44eeb16052da1"],
62: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\research-core_SKILL_07.md","2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"],
63: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\research-analysis_SKILL_07.md","c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"],
}
def fetch(i):
    p,d=items[i]
    return checked(t5/p,d)

def fresh(p,b):
    eq(p.name+' new',p.exists(),False)
    with p.open('xb') as f:
        eq(p.name+' bytes',f.write(b),len(b))
    checked(p,sha256(b).hexdigest())

if __name__=='__main__':
    me=sys.argv[1]
    checked(Path(__file__),me)
    receipt(bound(2),paths[1][1])
    bound(1)
    bound(3)
    release=bound(7).decode('utf-8-sig').splitlines()
    for i in (9,56,57,58):
        fetch(i)
    first=fetch(59)
    proof=fetch(60).decode('utf-8-sig').splitlines()
    eq('preserve first draft',[s for s in proof if s.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+items[59][1]])
    eq('original gate status preserved',proof[-1],'RESULT: REFUSE')
    eq('causes',proof[-4],'flags: 2')
    raw=fetch(61).decode('utf-8-sig').splitlines()
    for k,name in enumerate(['research-core','research-analysis']):
        target,digest=items[62+k]
        eq('specific condition '+name,proof[-3+k].startswith('line 9: digest '+digest[:12]),True)
        eq('same raw cause '+name,proof[-3+k] in raw,True)
        eq('released skill '+name,name+' '+digest in release,True)
        source=Path.home()/'.codex'/'skills'/name/'SKILL.md'
        eq('active file',str(source),["C:\\Users\\12254\\.codex\\skills\\research-core\\SKILL.md","C:\\Users\\12254\\.codex\\skills\\research-analysis\\SKILL.md"][k])
        b=checked(source,digest)
        fresh(t5/target,b)
        eq('source == evidence '+name,b==fetch(62+k),True)
    src=first.decode('utf-8')
    lines=src.splitlines(keepends=True)
    old='第 07 版 research-core 与 research-analysis 的摘要依次为 '+items[62][1]+'、'+items[63][1]+' [C07][C58]。'
    eq('line 9',lines[8].rstrip('\r\n'),old)
    new=old[:-1]+'[C62][C63]。两项分别绑定本机原技能目录 research-core 和 research-analysis 中 SKILL.md 的原字节留档 [C07][C58][C62][C63]。'
    lines[8]=lines[8].replace(old,new)
    eq('closing fence',lines[-1].strip(),'```')
    block=r"""C62 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\records\research-core_SKILL_07.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\records\research-analysis_SKILL_07.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"""
    eol='\r\n' if lines[8].endswith('\r\n') else '\n'
    lines[-1:-1]=[s+eol for s in block.splitlines()]
    newtext=''.join(lines)
    restored=''.join(lines[:-3]+lines[-1:]).replace(new,old)
    eq('unamended bytes exact',restored.encode('utf-8')==first,True)
    orig=Path(items[59][0]).name
    second='PLAN_ORIGIN_29B_r2.md'
    delta=''.join(unified_diff(src.splitlines(True),lines,fromfile=orig,tofile=second,n=1))
    fresh(here/'records'/'plan_r2.diff',delta.encode('utf-8'))
    fresh(here/second,newtext.encode('utf-8'))
    for i in (56,57,59,60,61):fetch(i)
    checked(Path(__file__),me)
    print('REVISION FILES ONLY. No check of identity executed.')
