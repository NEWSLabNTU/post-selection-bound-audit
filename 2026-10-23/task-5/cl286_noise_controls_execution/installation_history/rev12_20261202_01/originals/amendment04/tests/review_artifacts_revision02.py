# -*- coding: utf-8 -*-
"""Review-only source snapshot/diffs/procedure. Does not build a manifest, tar, freeze or binding."""
import ast
import difflib
import hashlib
import json
from pathlib import Path
TASK=Path(__file__).resolve().parents[2];PKG=TASK/'amendment04';OLD=TASK/'amendment04_revision02_baseline';OUT=TASK/'amendment04_revision02_checks'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,v):p.write_bytes((json.dumps(v,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode())
source={}
for p in PKG.rglob('*'):
    rel=p.relative_to(PKG)
    if p.is_file() and rel.parts[0] not in ('tests','__pycache__') and p.name!='manifest.json' and p.suffix!='.pyc':source[p.relative_to(TASK).as_posix()]=sha(p)
for p in (TASK/'amendment04_authority').glob('*.md'):source[p.relative_to(TASK).as_posix()]=sha(p)
snapshot=OUT/'SOURCE_REVIEW_CANDIDATE.json'
put(snapshot,dict(status='candidate; not approved; not a release manifest',deployed_sources=source,
                 builder_script_sha256=sha(PKG/'tests/release_revision01.py'),verifier_script_sha256=sha(PKG/'tests/verify_release_revision01.py')))
diff=[];files=[]
for p in sorted(PKG.rglob('*')):
    if not p.is_file() or p.suffix not in ('.py','.json') or '__pycache__' in p.parts:continue
    rel=p.relative_to(PKG);old=OLD/rel
    if old.exists() and old.read_bytes()==p.read_bytes():continue
    previous=old.read_text(encoding='utf-8').splitlines(keepends=True) if old.exists() else []
    current=p.read_text(encoding='utf-8').splitlines(keepends=True)
    diff.extend(difflib.unified_diff(previous,current,fromfile='before/'+rel.as_posix(),tofile='after/'+rel.as_posix()))
    files.append(dict(path=rel.as_posix(),old_sha256=sha(old) if old.exists() else None,new_sha256=sha(p)))
(OUT/'SOURCE.diff').write_bytes(''.join(diff).encode());put(OUT/'CHANGED_FILES.json',files)
def assertions(p):
    body=p.read_text(encoding='utf-8');tree=ast.parse(body);out=[]
    for n in sorted(ast.walk(tree),key=lambda n:getattr(n,'lineno',0)):
        if isinstance(n,ast.Call) and (getattr(n.func,'attr',None) or getattr(n.func,'id',None)) in ('eq','true','check','compare','stop'):
            out.append(dict(line=n.lineno,expression=ast.get_source_segment(body,n),ast=ast.dump(n,include_attributes=False)))
    return out
changes=[]
for p in sorted((OLD/'tests').glob('*.py')):
    new=PKG/'tests'/p.name
    if not new.exists():continue
    a,b=assertions(p),assertions(new)
    blocks=[]
    matcher=difflib.SequenceMatcher(None,[x['ast'] for x in a],[x['ast'] for x in b],autojunk=False)
    for tag,i,j,k,l in matcher.get_opcodes():
        if tag!='equal':blocks.append(dict(kind=tag,old=a[i:j],new=b[k:l]))
    if blocks:changes.append(dict(file='tests/'+p.name,changes=blocks))
put(OUT/'ASSERTION_SOURCE_DIFF.json',changes)
builder=PKG/'tests/release_revision01.py';verifier=PKG/'tests/verify_release_revision01.py'
for p in (builder,verifier):ast.parse(p.read_bytes())
v2=TASK/'BINDINGS_CL286_TRUTH_v2.json'
remote_python=json.loads((PKG/'config.json').read_text(encoding='utf-8'))['launch']['python']
rows='\n'.join('| `'+n+'` | `'+v+'` |' for n,v in sorted(source.items()))
doc=f'''# Amendment 04 可复现发行程序（未执行）

本次 CL401 修订派发 02 只交付程序、候选源码和一次性合成元数据测试，不批准、不生成正式发行文件。构建者为“Codex 执行会话（后续独立发行派发）”；独立核对者为“原复审会话（CL401 第 12–17 条消解核对）”。审查方必须在后续派发中确认这两个身份与精确输入 SHA。未经审查的源码、构建器或核对器变动一律停止，重新复审。

构建器：`{builder}`，SHA-256 `{sha(builder)}`。
独立核对器：`{verifier}`，SHA-256 `{sha(verifier)}`。两者均在部署包外，不被生产入口导入；本次已按第 15 条将两个脚本原样复制到一次性合成任务，完成构建、独立核对与生产 freeze_time/receipt_text 读取测试；正式发行命令未执行。结果见 amendment04_work/revision02_release_metadata1/results.json。
源码候选：`{snapshot}`，SHA-256 `{sha(snapshot)}`。审查方核准它后，候选字节保持不动；另出 `RELEASE_APPROVAL.json`，其 SHA 在发行派发中独立给出。审批记录必须有 `approved: true`、`source_snapshot_sha256`、`builder_script_sha256`、`verifier_script_sha256`、`approved_by`、`builder`、`reviewer`、`review_reference` 和 `signed_at`；不得由构建器自签。
v2 输入：`{v2}`，SHA-256 `{sha(v2)}`。

## 精确成员与排除项

下表是待复审的完整源码成员集合；tar 另增加唯一生成成员 `amendment04/manifest.json`。manifest 只列 `amendment04/` 内的源文件相对路径，覆盖全部生产导入模块、vendor、配置与内部依据。外部两份 T8 依据列于完整成员表，独立校验。所有测试、构建/核对脚本、历史 manifest、pycache、日志、接续载荷、冻结记录、绑定文件和本回报均排除，避免自引用。tar 不允许目录项、软/硬链接、重复名、绝对路径或 `..`。

| tar 源码成员 | 审查候选 SHA-256 |
|---|---|
{rows}

## 后续获准后的命令与顺序

1. 审查方确认 CL401 第 12–17 条消解通过并发布审批记录 SHA；执行方先验证所有上列 SHA。保留旧包、旧记录和当前候选；新输出目录必须不存在。
2. 已批准源码 → manifest → 确定性 tar（mtime=0、uid/gid=0、mode=0644、排序成员）→ 含 manifest/tar 摘要、构建/审查身份、审批引用及时间的签署冻结记录 → 引用该冻结的 v3。
3. 在本机 PowerShell 执行下面命令。`APPROVAL_SHA_FROM_DISPATCH` 必须替换为后续派发的摘要；未给定就不得执行。输出仅到新目录，绝不覆盖旧发行。

```powershell
& 'C:\\Users\\12254\\AppData\\Local\\Programs\\Python\\Python39\\python.exe' -B '{builder}' --approval '{TASK / 'RELEASE_APPROVAL.json'}' --approval-sha APPROVAL_SHA_FROM_DISPATCH --snapshot '{snapshot}' --snapshot-sha {sha(snapshot)} --v2 '{v2}' --v2-sha {sha(v2)} --output '{TASK / 'amendment04_release_reviewed_01'}'
& 'C:\\Users\\12254\\AppData\\Local\\Programs\\Python\\Python39\\python.exe' -B '{verifier}' --release '{TASK / 'amendment04_release_reviewed_01'}' --approval '{TASK / 'RELEASE_APPROVAL.json'}' --approval-sha APPROVAL_SHA_FROM_DISPATCH --snapshot '{snapshot}' --snapshot-sha {sha(snapshot)} --v2 '{v2}' --v2-sha {sha(v2)} --extract-new '{TASK / 'amendment04_release_verify_01'}' --tree '{TASK / 'amendment04_release_verify_01'}'
```

4. 原复审会话独立运行第二条核对命令：核对 manifest 的完整成员集合、tar 每项类型/路径/字节/SHA，限定新任务目录才提取，再核对已安装的本机树。审查方另将源码候选每一项直接与本机源码文件比较，防止候选或脚本被替换。构建器自身也在写出前比较整个源集合和每个摘要；任何新增/缺失/变动都失败。
5. v3 与 v2 逐字段比较：只改顶层 `freeze_sha256`；在 `files` 新加 `authority_amendment04_dispatch` 与 `authority_amendment04_transport` 两条，其 path/SHA 必须等于配置最后两份 T8 依据。其余值（包括 CL168 许可、种子、数据路径、历史摘要、容量与训练规则）全部相等。构建器不读取任何真值、结果或远端输入。
6. 输出是 `manifest.json`、`amendment04_deploy.tar`、`CODE_FREEZE_CL286_AMENDMENT_04.md`、`BINDINGS_CL286_TRUTH_v3.json`、`RELEASE_INPUTS.json`；执行方把全部摘要、确切命令、环境、身份及逐成员核对结果写入后续发行回报。冻结 JSON 身份块的 signed_at 必须由构建器在实际生成冻结记录时取当前带时区时间；source_approved_at 单独保留审批记录 signed_at。批准人、构建者、核对者、审批引用及四份 SHA（审批、源码快照、构建器、核对器）必须与独立钉住的审批逐项一致。核对器拒绝未来或早于源码批准的冻结时间。生产 freeze_time 与回执格式保持原样。

## 后续部署核对

用户已告知训练结束；后续派发如获准部署，第一条远端命令仍是 `nvidia-smi`。本次没有执行。届时先上传到新的本任务自建校验目录；先核对 tar 与审批 SHA，再用同一独立核对器的 `--tree` 对本机及远端安装树逐成员核对，不能直接覆盖旧包。远端执行标准形式：

```text
{remote_python} -B /home/thsxw/cl131/cl286_noise_controls_execution/release_tools/verify_release_revision01.py --release NEW_REVIEWED_RELEASE_DIRECTORY --approval INDEPENDENTLY_PINNED_RELEASE_APPROVAL.json --approval-sha APPROVAL_SHA_FROM_DISPATCH --snapshot APPROVED_SOURCE_REVIEW_CANDIDATE.json --snapshot-sha {sha(snapshot)} --v2 PRESERVED_BINDINGS_CL286_TRUTH_v2.json --v2-sha {sha(v2)} --tree NEW_TASK_OWNED_INSTALLED_TREE
```

上述远端解释器必须以已批准 `config.launch.python` 为准（本地核对后填入命令）；目录参数须在后续发行派发中给出绝对路径并核实属于本任务。独立核对者须记录两份 T8 依据在两端的摘要一致；按后续派发逐条重核允许读取的非真值绑定 SHA，不能用本次源码字符串检查冒充远端实测。未获得所需非真值输入读取权限或资料就停止，不能跳过。实际文件系统、SSH、训练身份、容量和 a–j 预检仍需后续真实环境验证；truth 必须另行派发。
'''
(TASK/'RELEASE_PROCEDURE_AMENDMENT_04.md').write_bytes(doc.encode())
print('Review-only artifacts written; no manifest/tar/freeze/v3 generated')
