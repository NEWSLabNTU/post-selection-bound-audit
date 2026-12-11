"""Write a new draft only, preserving old procedures and all candidate bytes."""
from pathlib import Path
import datetime,hashlib,json,re
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent;N=B/'amendment04_revision11_candidate'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):
    with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(v,f,ensure_ascii=False,sort_keys=True,indent=2);f.write('\n')
old_snapshot=B/'amendment04_revision09_cl540_prelaunch/SOURCE_REVIEW_CANDIDATE_REV09_R1.json';old=json.loads(old_snapshot.read_bytes())
deployed={}
for p in (N/'amendment04').rglob('*'):
    rel=p.relative_to(N/'amendment04')
    if p.is_file() and rel.parts[0] not in ('tests','__pycache__') and p.name!='manifest.json' and p.suffix!='.pyc':deployed[p.relative_to(N).as_posix()]=sha(p)
for p in (N/'amendment04_authority').glob('*.md'):deployed[p.relative_to(N).as_posix()]=sha(p)
assert set(deployed)==set(old['deployed_sources'])
snapshot=C/'SOURCE_REVIEW_CANDIDATE_REV11.json'
save(snapshot,dict(builder_script_sha256=sha(N/'amendment04/tests/release_revision01.py'),verifier_script_sha256=sha(N/'amendment04/tests/verify_release_revision01.py'),candidate_task_root=str(N),deployed_sources=deployed,status='revision11 candidate; not approved; not a release manifest',supersedes_source_snapshot=str(old_snapshot),supersedes_source_snapshot_sha256=sha(old_snapshot)))
old_doc=B/'RELEASE_PROCEDURE_AMENDMENT_04_REVISION_08.md';body=old_doc.read_text(encoding='utf-8')
body=body.replace('amendment04_revision08_candidate','amendment04_revision09_candidate_r1').replace('amendment04_release_reviewed_rev08','amendment04_release_reviewed_rev09').replace('amendment04_release_verify_rev08','amendment04_release_verify_rev09').replace('RELEASE_APPROVAL_REV08','RELEASE_APPROVAL_REV09_R1')
body=body.replace(str(old_snapshot),str(snapshot)).replace(sha(old_snapshot),sha(snapshot))
body=body.replace("'amendment04_release_reviewed_01'","'amendment04_revision09_candidate_r1/amendment04_release_reviewed_rev09'").replace("'amendment04_release_verify_01'","'amendment04_revision09_candidate_r1/amendment04_release_verify_rev09'")
for key,value in old['deployed_sources'].items():body=body.replace(value,deployed[key])
body=body.replace('修订 08','修订 09 r1').replace('CL519','CL535 / CL540')
body=body.replace('候选的生产文件仅 cl286_truth.py 相对修订 07 改动；','候选相对修订 08 只改 cl286_roles.py、cl286_truth.py、cl286_controller.py；其中 r1 相对原修订 09 仅改控制端第 208 行。')
body=body.replace('用户已告知训练结束；','未来启动时须重新只读确认训练状态；')
header='''# CL540：修订 09 r1 发行程序草稿，未执行

本草稿取代修订 08 发行程序及其路径勘误稿；旧文件保留。本次只写草稿和源码候选清单，不批准、不执行发行构建、冻结、v3、安装、部署、正式预检或真值阶段。

路径修正：构建输出、初次核对、安装供应根及安装后核对全部统一到本任务的 `amendment04_revision09_candidate_r1/amendment04_release_reviewed_rev09`；核对提取根统一到同一候选目录下的 `amendment04_release_verify_rev09`。安装程序的规范生产任务根仍是原任务根。构建器要求输出在候选 TASK 之内，故不能改为生产任务根下的旧 `_01` 目录。程序中的两个安装供应根断言同时更新。执行前新输出目录必须不存在。

P8 新增启动留存：本轮不改生产代码。未来每次获准真值启动/接续之前，以绑定的 241 生产解释器只读取得 Python、numpy、h5py 三个版本及解释器绝对路径、UTC+08 时间；原始 stdout、stderr、退出码、脚本前后摘要保存在新的本机 `startup_records/<派发指定ID>/`。先 nvidia-smi；查询无真值读取、无服务器写入。版本不符后续派发要求或查询失败即停止，不借用历史查询替代当次记录。

下列两个文件只供后续复审，尚未执行：

'''
header+='- 启动记录驱动：`'+str(C/'p8_startup_versions_driver.py')+'`；SHA-256 `'+sha(C/'p8_startup_versions_driver.py')+'`。\n'
header+='- 只读远端查询：`'+str(C/'p8_startup_versions_query.py')+'`；SHA-256 `'+sha(C/'p8_startup_versions_query.py')+'`。\n\n'
header+='未来获准后先运行驱动，参数 `--record-id` 取该次启动派发的唯一 ID，`--config-sha` 取已冻结配置摘要，`--query-sha` 固定上列查询摘要。完成记录后再运行对应控制端命令。正文保留的安装/恢复代码块须先原样落成独立脚本，记录 SHA，获审后方可执行；本草稿不构成对这些一次性操作的批准。\n\n'
header+='限制：历史打分 numpy 版本查不到（P1 关闭）；小夹具 L<=1、P32 空不能证明全规模收益文件。P14 全规模设计须另行批准才能运行。发行方还须审查本轮补证的全部停止项、P13 启动时限证据、全规模演练结果，再提供独立审批。\n\n'
out=B/'RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md'
with out.open('x',encoding='utf-8',newline='\n') as f:f.write(header+body)
# Exact path consistency checks, no installer or release code is executed.
assert "'amendment04_release_reviewed_01'" not in body and "'amendment04_release_verify_01'" not in body
assert 'amendment04_revision08_candidate' not in body
assert str(N/'amendment04_release_reviewed_rev09') in body
assert "task / 'amendment04_revision09_candidate_r1/amendment04_release_reviewed_rev09'" in body
save(R/'RELEASE09_DRAFT_BUILD.json',dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),source_document=str(old_doc),source_sha256=sha(old_doc),draft=str(out),draft_sha256=sha(out),snapshot=str(snapshot),snapshot_sha256=sha(snapshot),script_sha256=sha(Path(__file__)),deployed_members=len(deployed),release_executed=False,version_query_executed=False))
print(json.dumps({str(p):sha(p) for p in (out,snapshot)},indent=2))
