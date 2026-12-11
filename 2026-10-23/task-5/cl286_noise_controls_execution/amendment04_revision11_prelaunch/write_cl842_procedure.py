"""Prepare CL842 release instructions using only the bound predecessor and accepted supplementary clauses."""
import difflib
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TASK = HERE.parent
T5 = TASK.parent
OLD = TASK/'RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md'
NEW = TASK/'RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md'
SUPP = T5/'cl817_cl286_release_b3_p6/SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r5.md'
SNAP = HERE/'SOURCE_REVIEW_CANDIDATE_REV11.json'
PREV = TASK/'amendment04_revision09_cl540_prelaunch'
CAND = TASK/'amendment04_revision11_candidate'
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def fresh(path,raw):
    with path.open('xb') as f:
        f.write(raw)
def main():
    assert digest(OLD)=='880332177c1c29cf82dad426b1245116b253f1e4107dc7a2489c757863edaec0'
    assert digest(SUPP)=='00f81fdd52926f4ae7f6d82eb8369e6c1318c15966947553f2d3c5669613b15f'
    old=OLD.read_bytes()
    assert b'\r' not in old
    before=old.decode().splitlines(keepends=True)
    b3=SUPP.read_text(encoding='utf8')
    block=b3[b3.index('## 1 '):b3.index('## 4 ')].rstrip('\n')
    b3src='cl817_cl286_release_b3_p6/SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r5.md'
    block='B3 执行条文原文（出处：'+b3src+'，第 1–3 节；以下原文中的编号引用与章节号均指该补充）。\n\n'+block+'\n\n'
    extra="""
未来另行获准后，下列条文适用于对应步骤：

- 构建与独立核对均用 `python -B`，不加 `-O`，环境变量 `PYTHONOPTIMIZE` 未设置。将实际命令行和该变量的实测读数记入构建记录。（出处：B3 r5 第 5a 节。）
- 构建中途失败时保留半截输出目录及原始输出。先写明处置，再用新的输出目录重建；不覆盖或复用半截输出目录，不读取任何标签。（出处：cl821_cl286_gate_cl819_review/GATE_CL821_CL819_REVIEW.md，S3。）
- 每次真值启动和接续前，只读记录本机 D 盘的实际剩余字节数，须达到已绑定配置的 `desktop.free_bytes`（80,000,000,000 字节）；正式预检按同一下限检查。（出处：修订 11 的 amendment04/config.json 的 desktop.free_bytes 和 amendment04/cl286_preflight.py 的 desktop_checks。）
- 每次真值启动后，在 241 只读记录本次真值进程实际的 I/O 调度类别与级别，绑定进程身份和观测时间；与 best-effort 7 不符时交审查方处理。（出处：cl821_cl286_gate_cl819_review/GATE_CL821_CL819_REVIEW.md，S1。）
- 真值启动前，在 241 只读复跑 CL822 第 B 部分同一表格检查。核对 amendment04_revision10_cl822_tables/check_tables.py（SHA-256 45db1b66d3d4c55b3e5532e4e65c772fb7378e1ef4bae8a73708140ee471bb64），三颗种子的各项观察与判据均须与该目录 stdout.txt（SHA-256 4beaaa7b0fb0c967b0228c87cda0d62b94b02d578e4bd23161fa55a04d6d7a57）逐项相同；差异停报。（出处：CL822 第 B 部分的脚本与原始输出、CL821 的 M3。）
"""
    snap=json.loads(SNAP.read_bytes())
    changes={
       'amendment04_revision09_candidate_r1':'amendment04_revision11_candidate',
       'amendment04_revision09_cl540_prelaunch':'amendment04_revision11_prelaunch',
       'amendment04_release_reviewed_rev09':'amendment04_release_reviewed_rev11',
       'amendment04_release_verify_rev09':'amendment04_release_verify_rev11',
       'SOURCE_REVIEW_CANDIDATE_REV09_R1.json':SNAP.name,
       'RELEASE_APPROVAL_REV09_R1.json':'RELEASE_APPROVAL_REV11.json',
       '8d704638b13f2a8b2e6fad85ba0535a06c55c06481ef794f8b126663f9ebd8cc':digest(SNAP),
       '5857da1e4588145ca9b1d3d6763e586a0e56e77d5c8f4cca1f8acde372bef547':snap['deployed_sources']['amendment04/cl286_truth.py'],
    }
    after=[];provenance={}
    for pos,line in enumerate(before,1):
        s=line
        for a,b in changes.items():
            s=s.replace(a,b)
        if pos==1:s='# CL842：修订 11 发行程序草稿，未执行\n'
        if pos==3:s=s.replace('修订 08 发行程序及其路径勘误稿','修订 09 r1 发行程序草稿')
        if pos==18:s=s.replace('修订 09 r1','修订 11')
        if pos in (20,72):s=s.replace('CL535 / CL540 修订 09 r1','CL838 / CL842 修订 11')
        if pos==22:s=s.replace('候选相对修订 08','历史与来由：修订 09 r1 候选相对修订 08').replace('正式 config.json','修订 11 相对修订 09 r1 的发行源码成员仅 cl286_truth.py 的摘要不同。正式 config.json')
        if pos==29:s=block
        if pos==31:s+=extra
        if s!=line:provenance[pos]=4 if pos in (29,31) else 1
        after.extend(s.splitlines(keepends=True))
    output=''.join(after).encode()
    matcher=difflib.SequenceMatcher(None,before,after,autojunk=False)
    hunks=[];patch=['--- '+OLD.name+'\n','+++ '+NEW.name+'\n']
    for op,i,j,u,v in matcher.get_opcodes():
        if op=='equal':continue
        props={provenance[n] for n in range(i+1,j+1) if n in provenance}
        if not props and op=='insert' and i in (31,32) and ''.join(after[u:v]).strip() in extra.strip():props={4}
        assert len(props)==1,(op,i,j,u,v,props)
        def fmt(start,end):
            return (str(start+1) if end-start==1 else str(start if start==end else start+1)+','+str(end-start))
        header='@@ -'+fmt(i,j)+' +'+fmt(u,v)+' @@'
        patch.append(header+'\n');patch+=['-'+s for s in before[i:j]]+['+'+s for s in after[u:v]]
        hunks.append(dict(number=len(hunks)+1,header=header,old_start0=i,old_end0=j,new_start0=u,new_end0=v,property=props.pop()))
    for name,h in [('p8_startup_versions_driver.py','235b396e2d62ad6e8676fc79205e1d656cac52ef7c48bbcb4af863e96353e854'),('p8_startup_versions_query.py','33e29ac7d28c22c251c0819f3d9653462831ca80633c937cd42a924fc74de49f')]:
        assert digest(PREV/name)==h
        if not (HERE/name).exists():fresh(HERE/name,(PREV/name).read_bytes())
        assert digest(HERE/name)==h
    fresh(NEW,output)
    fresh(HERE/'DRAFT_R11_FULL.diff',''.join(patch).encode())
    fresh(HERE/'DRAFT_R11_HUNKS.json',(json.dumps(hunks,indent=2)+'\n').encode())
    print('Generated',NEW.name,digest(NEW),len(hunks),'hunks')
if __name__=='__main__':main()
