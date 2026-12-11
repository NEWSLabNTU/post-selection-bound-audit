# CL286 amendment 04 revision 04 回报：按派发停下，未完成验收

时间：2026-11-20T16:52:13+08:00（Asia/Taipei）。状态：**STOPPED — Windows 链接创建权限不足**。

任务书 SHA-256：`9fac0222960aaf19049abe3d85e0680cde82f66f4bc629a121884b1143377f81`。指定确认文件及全部输入摘要均先核对通过。

本机执行 `Path.symlink_to` 创建要求的悬空文件链接时返回 `OSError: [WinError 1314] 客户端没有所需的特权`。派发 Item 4 明确要求：

> If this machine cannot create links without elevation, stop and report rather than skip the case.

因此在该异常后停止实现和测试，没有提升权限、改用其他链接形式、跳过链接案例或继续执行后续测试。已完成的内容是候选修改及部分隔离证据，**不宣称 findings 22–24 已全部验收，不批准安装或冻结**。本次没有正式构建、冻结、发行、安装或部署，没有连接服务器。

## 1. 修改范围与输入摘要

七个受保护文件逐项前后相同：

| 文件（相对任务根） | 修改前 SHA-256 | 修改后 SHA-256 | 结果 |
|---|---|---|---|
| `amendment04/tests/verify_release_revision01.py` | `a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4` | `a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4` | UNCHANGED |
| `amendment04/cl286_controller.py` | `bc8f67c7b35e9692c31fa5559857e3792af1698d6aa4173f587f7ba6b1af6e1c` | `bc8f67c7b35e9692c31fa5559857e3792af1698d6aa4173f587f7ba6b1af6e1c` | UNCHANGED |
| `amendment04/cl286_truth.py` | `a79f3f532ee6fcb08b034c9e26b3927fae98560cea3e1d212eb7955d8f8d9b7b` | `a79f3f532ee6fcb08b034c9e26b3927fae98560cea3e1d212eb7955d8f8d9b7b` | UNCHANGED |
| `amendment04/cl286_preflight.py` | `52aad52afdcba5593a687225244bb51580f812218c91083e27ed38ea7375ecae` | `52aad52afdcba5593a687225244bb51580f812218c91083e27ed38ea7375ecae` | UNCHANGED |
| `amendment04/cl286_runtime.py` | `d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f` | `d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f` | UNCHANGED |
| `amendment04/config.json` | `09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03` | `09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03` | UNCHANGED |
| `amendment04/tests/release_revision01.py` | `133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4` | `133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4` | UNCHANGED |

其余输入和允许修改项：

| 文件（相对 task-5） | 修改前 SHA-256 | 修改后 SHA-256 |
|---|---|---|
| `cl412_gate_heldout_v0_7_cl286_revision03/CONFIRMATION_CL286_AMENDMENT_04_REVISION_03.md` | `bd253e82febce8141b5c11f2958d892df3a55c1698a7759bd3d8bea4f23e6eca` | `bd253e82febce8141b5c11f2958d892df3a55c1698a7759bd3d8bea4f23e6eca` |
| `cl286_noise_controls_execution/RELEASE_PROCEDURE_AMENDMENT_04.md` | `aaa43da937cb4cefaad0a7f60946d3dab4e65b83a2490a845fa70530ee5561d6` | `bd4cb00c68a0db11c9e1e033f17f5bd53408d5730a819ab1a0c3b6c5215b9022` |
| `cl286_noise_controls_execution/amendment04/tests/revision03_runtime_root.py` | `d9c5efe6603f1ee08e4aea2850396848fd30517f8b295c8e8d3921d572f268d9` | `53de021ff0deb7970fe5a23669c77c74d18f2b8bb70932fd41e0acb7eb154c7f` |

`amendment04/` 原有 66 个文件中，仅 `tests/revision03_runtime_root.py` 改动，唯一新增文件为 `tests/revision04_install.py`；其他 65 个文件均逐项摘要相同。前后库存和范围证据见 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision04_checks\SCOPE_PROOF.json`。其他新增辅助与证据文件均在 `amendment04_revision04_checks/`，所有测试产物均在 `amendment04_work/revision04_fixture/`。本回报为派发明确要求的输出。

## 2. 发布程序候选修改

文件：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04.md`。
新 SHA-256：`bd4cb00c68a0db11c9e1e033f17f5bd53408d5730a819ab1a0c3b6c5215b9022`。

原第 1–47 行（含换行字节）以及从“后续部署核对”开始的全部内容均逐字节相同；只替换“运行位置与安装”节。完整差异基于输入 `aaa43da937cb4cefaad0a7f60946d3dab4e65b83a2490a845fa70530ee5561d6`，保存在 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision04_checks\RELEASE_PROCEDURE.diff`，SHA-256 `e96a59a1840eee54f0e4cbd98998893d383574739a08a7f4a1eb9b5edfa60e17`。

候选程序实现：先核对全部输入，持久保存原状态清单，再暂存和核对完整新内容；暂存成功后才发布持久 JOURNAL，随后逐目标替换，rename 前后分别写 intent 与结果。若在暂存期间中断而 JOURNAL 尚不存在，恢复程序依据预先同步的 ORIGINAL_STATE，先确认生产目标未动，再建立恢复日志；不会颠倒“暂存成功后才开始生产 rename”的顺序。恢复保留已放入的新内容、恢复原件并核对六目标，处理自己在 rename 后而日志更新前再次中断的情况。

保留 verifier 先核对固定摘要，复制暂存后移到 release_tools；文档给出安装后核对命令及后续构建工具归档根。路径检查逐个 lstat 词法组件，在 resolve 前拒绝重解析项，并检查规范根、包含关系和 pending 排除。**链接拒绝逻辑已有候选实现，但本机权限阻止了指定实测，不能称其通过。**

新增节全文：

---

## 运行位置与安装

以下是后续获准发行后的运行合同，本次修订 03 不执行正式构建、冻结、安装或部署。

**唯一桌面运行位置。** 控制器固定为 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py`，其解析后的任务根固定为 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution`。预检、真值阶段、`--attach`、`--continue` 以及每次桌面重启后的接续均使用这个绝对路径。代码的 `Path(__file__).resolve().parent.parent` 得到该任务根，`task.parent / 'cl149_seed2_usability_gate' / 'DEV_TRUTH_ACCESS_LOG.md'` 因而恰好指向正式日志 `D:\Codex\2026-10-23\task-5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`；与当前工作目录或控制器会话时间戳无关。不得迁移任务根、日志或其解析目标，不得通过另一副本或新建链接替代这个位置。

**安装前提与工具位置。** 原第 40–41 行的构建和核对命令都是安装前命令；第 41 行的 `--extract-new` 只用于首次创建核对树。先完成原文要求的独立审批、发行核对和全成员提取核对，确认没有其他本地安装、恢复或控制器进程并发使用这些路径。失败后必须运行下方恢复程序且成功，才能再运行任何控制器命令；不得用安装历史中的控制器充当启动器。远端分离进程正在等待时，只准使用该运行原来的同一冻结、同一绑定重新安装，且下方恢复程序须先在本次隔离测试中证明有效。安装和恢复均不停止、不重启、不发信号、不联系远端运行。

首次安装前的原包含 reviewed builder/verifier。安装程序将精确核对过的 verifier 保存在 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\release_tools\verify_release_revision01.py`，固定 SHA-256 `a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4`；以后安装直接复用该副本。已有该文件但摘要不同即在任何写入前停止，不覆盖。后续构建的保留源码/工具根明确为 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\installation_history\FIRST_INSTALL_ID_FROM_DISPATCH\originals`：builder 和 verifier 分别在其 `amendment04\tests\release_revision01.py`、`amendment04\tests\verify_release_revision01.py`。FIRST_INSTALL_ID 是首次归档含 tests 原包的安装 ID，不能猜最新 ID；先核对 builder SHA `133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4` 和上述 verifier SHA。后续构建须有新派发，重新确认该归档根的完整源码、依据、审批和输出位置；不能从不含 tests 的当前运行包推断工具路径，也不能直接照搬第 40 行的旧工具路径。

**暂存、记录、替换。** 六个安装目标是 `amendment04/`、`amendment04_authority/` 及根目录的 `CODE_FREEZE_CL286_AMENDMENT_04.md`、`BINDINGS_CL286_TRUTH_v3.json`、`amendment04_deploy.tar`、`RELEASE_INPUTS.json`。第一步完成全部发行、核对树、摘要、原目标和 verifier 检查。程序逐个对词法路径组件使用不跟随链接的 lstat；仅 FileNotFoundError 代表缺失，任何重解析点（包括悬空项）都拒绝。供应根及全部祖先在 resolve 前检查，随后要求固定规范任务根、固定发行/核对目录和包含关系，明确拒绝 access_log_pending 内的目标。普通缺失根文件仍可安装。操作期间需保持这些路径无并发改动；程序不是对恶意并发替换路径的锁定协议。

第二步在 `installation_history/<ID>/staging/` 复制全部新内容，逐一检查完整文件/目录集合与 SHA 并 fsync 文件，未成功前不移动生产目标。开始暂存前先持久保存只读用途的 `ORIGINAL_STATE.json`，记录六目标的原存在性、类型、全部文件摘要和目录集合；这不是开始移动的许可。暂存成功后才发布并 fsync `JOURNAL.json`，记录原状态、预期新状态、每项目标 moved_out/moved_in 和下一步 intent；首次 rename 前它必须存在。原目标逐一移到 `originals/`，对应暂存目标逐一移回规范位置；每次 rename 前写 intent、之后更新结果，更新以临时文件 flush/fsync 后原子替换。最终写 `INSTALLED_FILES.json` 并将日志标记 installed。已核对 verifier 也先复制到本安装历史并核对/同步，日志发布后、六目标首次 rename 前放到 release_tools。

安装 ID 必须新建；四个摘要占位符必须来自后续独立派发。旧发行/核对树、v1/v2、运行记录和报告保留原位；旧六目标保存在本次 originals 中。`access_log_pending/` 与正式日志完全不属于安装/恢复清单，不创建、替换、移动、删除或读取其中内容。v3 本机副本不代表远端部署。

```powershell
$TaskRoot = 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
$ReviewedRelease = Join-Path $TaskRoot 'amendment04_release_reviewed_01'
$VerifiedTree = Join-Path $TaskRoot 'amendment04_release_verify_01'
$InstallId = 'INSTALL_ID_FROM_DISPATCH'
$ReleaseInputsSha = 'RELEASE_INPUTS_SHA_FROM_DISPATCH'
$ManifestSha = 'MANIFEST_SHA_FROM_DISPATCH'
$FreezeSha = 'FREEZE_SHA_FROM_DISPATCH'
$BindingsV3Sha = 'BINDINGS_V3_SHA_FROM_DISPATCH'
@'
# CL286_INSTALL_SEQUENCE_BEGIN
import hashlib, json, os, re, shutil, stat, sys
from pathlib import Path, PurePosixPath

CANONICAL_TASK = r'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
VERIFIER_SHA = 'a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4'
NAMES = ['amendment04', 'amendment04_authority', 'CODE_FREEZE_CL286_AMENDMENT_04.md',
         'BINDINGS_CL286_TRUTH_v3.json', 'amendment04_deploy.tar', 'RELEASE_INPUTS.json']

def require(ok, message):
    if not ok:
        raise ValueError(message)

def lexical(value):
    path = Path(value)
    require(path.is_absolute() and '..' not in path.parts, 'absolute lexical path required: ' + str(path))
    for part in list(reversed(path.parents)) + [path]:
        try:
            info = part.lstat()
        except FileNotFoundError:
            continue
        require(not (getattr(info, 'st_file_attributes', 0) & 1024) and not stat.S_ISLNK(info.st_mode),
                'reparse entry: ' + str(part))
    return path

raw_task = lexical(sys.argv[1])
canonical = lexical(CANONICAL_TASK).resolve(strict=True)
task = raw_task.resolve(strict=True)
require(task == canonical and task.is_dir(), 'noncanonical task root')
pending = task / 'access_log_pending'

def safe(value):
    path = lexical(value)
    resolved = path.resolve(strict=False)
    require(resolved != task and resolved.is_relative_to(task), 'outside task: ' + str(path))
    require(resolved != pending and not resolved.is_relative_to(pending), 'pending destination forbidden')
    return path

def present(path):
    safe(path)
    try:
        return path.lstat()
    except FileNotFoundError:
        return None

def sha(path):
    safe(path)
    return hashlib.sha256(path.read_bytes()).hexdigest()

def snapshot(path):
    info = present(path)
    if info is None:
        return dict(exists=False)
    if stat.S_ISREG(info.st_mode):
        return dict(exists=True, kind='file', sha256=sha(path))
    require(stat.S_ISDIR(info.st_mode), 'not a regular target: ' + str(path))
    files, directories = {}, []
    def walk(directory):
        for child in sorted(directory.iterdir()):
            item = present(child)
            require(item is not None, 'entry disappeared')
            relative = child.relative_to(path).as_posix()
            if stat.S_ISDIR(item.st_mode):
                directories.append(relative)
                walk(child)
            else:
                require(stat.S_ISREG(item.st_mode), 'not a regular file')
                files[relative] = sha(child)
    walk(path)
    return dict(exists=True, kind='directory', files=files, directories=sorted(directories))

def durable(path, value):
    safe(path)
    temporary = safe(path.with_name(path.name + '.writing'))
    with temporary.open('wb') as stream:
        stream.write((json.dumps(value, sort_keys=True, indent=2) + '\n').encode('utf-8'))
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)

def sync_files(path):
    state = snapshot(path)
    paths = [path] if state['kind'] == 'file' else [path / name for name in state['files']]
    for member in paths:
        with safe(member).open('r+b') as stream:
            os.fsync(stream.fileno())

def tag_path(tag):
    require(re.fullmatch(r'[A-Za-z0-9_-]+', tag), 'invalid installation ID')
    return safe(task / 'installation_history' / tag)

require(len(sys.argv) == 9, 'task release tree ID inputs manifest freeze bindings required')
release = lexical(sys.argv[2]).resolve(strict=True)
tree = lexical(sys.argv[3]).resolve(strict=True)
safe(release); safe(tree)
require(release == task / 'amendment04_release_reviewed_01', 'unexpected reviewed release root')
require(tree == task / 'amendment04_release_verify_01', 'unexpected verified tree root')
tag, inputs_sha, manifest_sha, freeze_sha, bindings_sha = sys.argv[4:9]
require(all(re.fullmatch(r'[0-9a-f]{64}', v) for v in (inputs_sha, manifest_sha, freeze_sha, bindings_sha)), 'dispatch SHA required')
history = tag_path(tag)
require(present(history) is None, 'installation ID already exists; restore it before using a new ID')
history_root = safe(task / 'installation_history')
if present(history_root) is not None:
    for old in history_root.iterdir():
        safe(old)
        plan_path = safe(old / 'ORIGINAL_STATE.json')
        if present(plan_path) is not None:
            journal_path = safe(old / 'JOURNAL.json')
            require(present(journal_path) is not None, 'unfinished installation: ' + old.name)
            prior = json.loads(journal_path.read_bytes())
            require(prior.get('phase') in ('installed', 'restored'), 'restore unfinished installation: ' + old.name)

# All source, digest, target and tool guards finish before any mutation.
require(sha(release / 'RELEASE_INPUTS.json') == inputs_sha, 'release inputs SHA')
inputs = json.loads((release / 'RELEASE_INPUTS.json').read_bytes())
members = inputs['members']
require(isinstance(members, dict) and members, 'empty members')
for name, digest in members.items():
    parts = PurePosixPath(name).parts
    require(parts and parts[0] in NAMES[:2] and len(parts) > 1 and '..' not in parts
            and '\\' not in name and ':' not in name and not name.startswith('/')
            and PurePosixPath(name).as_posix() == name, 'invalid member')
    require(re.fullmatch(r'[0-9a-f]{64}', digest), 'invalid member SHA')
require(members.get('amendment04/manifest.json') == manifest_sha, 'manifest member SHA')
require(inputs['freeze_identity']['manifest_sha256'] == manifest_sha, 'manifest identity SHA')
new = {}
observed = {}
for name in NAMES[:2]:
    new[name] = snapshot(tree / name)
    require(new[name].get('kind') == 'directory', 'missing package tree')
    observed.update({name + '/' + k: v for k, v in new[name]['files'].items()})
require(observed == members, 'verified member set/bytes differ')
require(sha(release / 'manifest.json') == manifest_sha, 'release manifest SHA')
roots = dict(zip(NAMES[2:], (freeze_sha, bindings_sha, inputs['freeze_identity']['package_sha256'], inputs_sha)))
for name, digest in roots.items():
    new[name] = snapshot(release / name)
    require(new[name] == dict(exists=True, kind='file', sha256=digest), 'root file SHA: ' + name)
before = {name: snapshot(task / name) for name in NAMES}
stable = safe(task / 'release_tools' / 'verify_release_revision01.py')
source_tool = stable if present(stable) is not None else safe(task / 'amendment04/tests/verify_release_revision01.py')
require(snapshot(source_tool) == dict(exists=True, kind='file', sha256=VERIFIER_SHA), 'reviewed verifier SHA differs')
for name in NAMES:
    for folder in ('staging', 'originals', 'interrupted_new'):
        safe(history / folder / name)

history.mkdir(parents=True)
plan = dict(version=1, task_root=str(task), installation_id=tag, before=before, new=new)
# This immutable pre-staging inventory permits recovery if staging dies before JOURNAL exists.
durable(history / 'ORIGINAL_STATE.json', plan)
stage = safe(history / 'staging'); stage.mkdir()
for name in NAMES:
    destination = safe(stage / name)
    if name in NAMES[:2]:
        shutil.copytree(tree / name, destination)
    else:
        shutil.copyfile(release / name, destination)
    require(snapshot(destination) == new[name], 'staged bytes differ: ' + name)
    sync_files(destination)
require({name: snapshot(task / name) for name in NAMES} == before, 'production changed while staging')
if present(stable) is None:
    temporary_tool = safe(history / 'reviewed_verifier.py')
    shutil.copyfile(source_tool, temporary_tool)
    require(sha(temporary_tool) == VERIFIER_SHA, 'copied verifier SHA')
    sync_files(temporary_tool)
(history / 'originals').mkdir()
(history / 'interrupted_new').mkdir()
journal = dict(plan, phase='staged', intent=None,
               targets={n: dict(moved_out=False, moved_in=False, restored=False) for n in NAMES})
durable(history / 'JOURNAL.json', journal)
if present(stable) is None:
    stable.parent.mkdir(parents=True, exist_ok=True)
    # Windows rename refuses to overwrite an existing destination.
    os.rename(temporary_tool, stable)
require(sha(stable) == VERIFIER_SHA, 'stable verifier SHA')
for name in NAMES:
    target = safe(task / name)
    archived = safe(history / 'originals' / name)
    require(snapshot(target) == before[name], 'target changed before rename: ' + name)
    if before[name]['exists']:
        journal.update(phase='installing', intent=dict(action='move_out', target=name))
        durable(history / 'JOURNAL.json', journal)
        target.rename(archived)
        journal['targets'][name]['moved_out'] = True
        journal['intent'] = None
        durable(history / 'JOURNAL.json', journal)
        require(snapshot(archived) == before[name], 'archived bytes differ')
    journal.update(phase='installing', intent=dict(action='move_in', target=name))
    durable(history / 'JOURNAL.json', journal)
    safe(stage / name).rename(target)
    journal['targets'][name]['moved_in'] = True
    journal['intent'] = None
    durable(history / 'JOURNAL.json', journal)
    require(snapshot(target) == new[name], 'installed bytes differ')
require({name: snapshot(task / name) for name in NAMES} == new, 'installed set/bytes differ')
durable(history / 'INSTALLED_FILES.json', dict(task_root=str(task), verified_members=members,
        root_files=roots, preserved_before=before, installed=new, verifier_sha256=sha(stable)))
journal.update(phase='installed', intent=None)
durable(history / 'JOURNAL.json', journal)
print(json.dumps(dict(installed=True, record=str(history / 'INSTALLED_FILES.json'))))
# CL286_INSTALL_SEQUENCE_END
'@ | & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B - $TaskRoot $ReviewedRelease $VerifiedTree $InstallId $ReleaseInputsSha $ManifestSha $FreezeSha $BindingsV3Sha
if ($LASTEXITCODE -ne 0) { throw 'Installation failed; run restore successfully before any controller command' }
```

**失败后的恢复。** 使用失败那次的安装 ID。恢复先检查原始清单及日志的一致性，并检查所有实际目标/归档。若暂存中断而 JOURNAL 尚未发布，程序先确认六个生产目标仍与 ORIGINAL_STATE 完全一致，再据它建立恢复日志；此时没有开始过生产 rename。若已移动，按归档和实际目标核对 rename 是否已生效，不能仅信最后一次已提交的布尔值。把任何已放入的完整或部分新目标保留在同次历史的 `interrupted_new/`，将已归档原件移回，未移动过的原件保持原位，并逐一验证六目标的原存在性、原文件字节摘要及目录集合。保留暂存残片、原始清单及日志供审查，不清理 pending 或日志。恢复自己的每一步也先持久记 intent、再 rename、再更新；中断后可重新执行相同恢复命令，已完成的再次执行只核对、不改文件。没有开始暂存的极早中断也不触碰生产目标。恢复完成前禁止换 ID 绕过未完成安装；恢复成功后才可用新 ID 重试。

```powershell
$TaskRoot = 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
$InstallId = 'FAILED_INSTALL_ID_FROM_DISPATCH'
@'
# CL286_RESTORE_SEQUENCE_BEGIN
import hashlib, json, os, re, shutil, stat, sys
from pathlib import Path, PurePosixPath

CANONICAL_TASK = r'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
VERIFIER_SHA = 'a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4'
NAMES = ['amendment04', 'amendment04_authority', 'CODE_FREEZE_CL286_AMENDMENT_04.md',
         'BINDINGS_CL286_TRUTH_v3.json', 'amendment04_deploy.tar', 'RELEASE_INPUTS.json']

def require(ok, message):
    if not ok:
        raise ValueError(message)

def lexical(value):
    path = Path(value)
    require(path.is_absolute() and '..' not in path.parts, 'absolute lexical path required: ' + str(path))
    for part in list(reversed(path.parents)) + [path]:
        try:
            info = part.lstat()
        except FileNotFoundError:
            continue
        require(not (getattr(info, 'st_file_attributes', 0) & 1024) and not stat.S_ISLNK(info.st_mode),
                'reparse entry: ' + str(part))
    return path

raw_task = lexical(sys.argv[1])
canonical = lexical(CANONICAL_TASK).resolve(strict=True)
task = raw_task.resolve(strict=True)
require(task == canonical and task.is_dir(), 'noncanonical task root')
pending = task / 'access_log_pending'

def safe(value):
    path = lexical(value)
    resolved = path.resolve(strict=False)
    require(resolved != task and resolved.is_relative_to(task), 'outside task: ' + str(path))
    require(resolved != pending and not resolved.is_relative_to(pending), 'pending destination forbidden')
    return path

def present(path):
    safe(path)
    try:
        return path.lstat()
    except FileNotFoundError:
        return None

def sha(path):
    safe(path)
    return hashlib.sha256(path.read_bytes()).hexdigest()

def snapshot(path):
    info = present(path)
    if info is None:
        return dict(exists=False)
    if stat.S_ISREG(info.st_mode):
        return dict(exists=True, kind='file', sha256=sha(path))
    require(stat.S_ISDIR(info.st_mode), 'not a regular target: ' + str(path))
    files, directories = {}, []
    def walk(directory):
        for child in sorted(directory.iterdir()):
            item = present(child)
            require(item is not None, 'entry disappeared')
            relative = child.relative_to(path).as_posix()
            if stat.S_ISDIR(item.st_mode):
                directories.append(relative)
                walk(child)
            else:
                require(stat.S_ISREG(item.st_mode), 'not a regular file')
                files[relative] = sha(child)
    walk(path)
    return dict(exists=True, kind='directory', files=files, directories=sorted(directories))

def durable(path, value):
    safe(path)
    temporary = safe(path.with_name(path.name + '.writing'))
    with temporary.open('wb') as stream:
        stream.write((json.dumps(value, sort_keys=True, indent=2) + '\n').encode('utf-8'))
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)

def sync_files(path):
    state = snapshot(path)
    paths = [path] if state['kind'] == 'file' else [path / name for name in state['files']]
    for member in paths:
        with safe(member).open('r+b') as stream:
            os.fsync(stream.fileno())

def tag_path(tag):
    require(re.fullmatch(r'[A-Za-z0-9_-]+', tag), 'invalid installation ID')
    return safe(task / 'installation_history' / tag)

require(len(sys.argv) == 3, 'task installation-ID required')
tag = sys.argv[2]
history = tag_path(tag)
require(present(history) is not None, 'installation history missing')
plan_path = safe(history / 'ORIGINAL_STATE.json')
if present(plan_path) is None:
    # No stage/rename can precede publication of ORIGINAL_STATE.
    require(all(p.name == 'ORIGINAL_STATE.json.writing' for p in history.iterdir()), 'missing original inventory')
    print(json.dumps(dict(restored=True, no_installation_started=True)))
    sys.exit(0)
plan = json.loads(plan_path.read_bytes())
require(plan['version'] == 1 and plan['task_root'] == str(task) and plan['installation_id'] == tag, 'wrong original inventory')
require(set(plan['before']) == set(NAMES) == set(plan['new']), 'wrong target set')
before = plan['before']
journal_path = safe(history / 'JOURNAL.json')
if present(journal_path) is None:
    # Staging was interrupted. No production rename is possible before durable JOURNAL.
    require({n: snapshot(task / n) for n in NAMES} == before, 'unjournaled production change')
    journal = dict(plan, phase='staging_interrupted', intent=None,
                   targets={n: dict(moved_out=False, moved_in=False, restored=False) for n in NAMES})
else:
    journal = json.loads(journal_path.read_bytes())
    require(all(journal[k] == plan[k] for k in plan), 'journal/inventory mismatch')
    require(set(journal['targets']) == set(NAMES), 'journal target set')

# Validate every path/tree before restore mutations; reconcile an interrupted rename
# from the actual archive/target locations, not just the last committed boolean.
for name in NAMES:
    archived = safe(history / 'originals' / name)
    actual = snapshot(archived)
    target_state = snapshot(task / name)
    snapshot(history / 'interrupted_new' / name)
    if actual['exists']:
        require(before[name]['exists'] and actual == before[name], 'original archive differs: ' + name)
    elif before[name]['exists']:
        require(target_state == before[name], 'original absent from both places: ' + name)
    if actual['exists'] or not before[name]['exists']:
        require(not (target_state['exists'] and present(history / 'interrupted_new' / name) is not None), 'preserved-new destination occupied')
if journal['phase'] == 'restored':
    require({n: snapshot(task / n) for n in NAMES} == before, 'restored state changed')
    print(json.dumps(dict(restored=True, already_restored=True)))
    sys.exit(0)
safe(history / 'interrupted_new').mkdir(exist_ok=True)
journal.update(phase='restoring', intent=None)
durable(journal_path, journal)
for name in NAMES:
    target = safe(task / name)
    archived = safe(history / 'originals' / name)
    preserved = safe(history / 'interrupted_new' / name)
    has_original = present(archived) is not None
    if has_original or not before[name]['exists']:
        if present(target) is not None:
            journal['intent'] = dict(action='preserve_new', target=name)
            durable(journal_path, journal)
            target.rename(preserved)
            journal['targets'][name]['moved_in'] = False
            journal['intent'] = None
            durable(journal_path, journal)
        if has_original:
            journal['intent'] = dict(action='restore_original', target=name)
            durable(journal_path, journal)
            archived.rename(target)
            journal['targets'][name]['moved_out'] = False
            journal['intent'] = None
            durable(journal_path, journal)
    require(snapshot(target) == before[name], 'restored bytes differ: ' + name)
    journal['targets'][name].update(moved_out=False, moved_in=False, restored=True)
    durable(journal_path, journal)
require({n: snapshot(task / n) for n in NAMES} == before, 'final restored state differs')
durable(history / 'RESTORED_FILES.json', dict(restored=before, original_inventory_sha256=sha(plan_path)))
journal.update(phase='restored', intent=None)
durable(journal_path, journal)
print(json.dumps(dict(restored=True, record=str(history / 'RESTORED_FILES.json'))))
# CL286_RESTORE_SEQUENCE_END
'@ | & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B - $TaskRoot $InstallId
if ($LASTEXITCODE -ne 0) { throw 'Restore failed; do not run any controller command' }
```

**安装后独立核对。** 安装成功且下列核对成功后，才可运行后面的任何控制器命令。若是失败恢复到原版，则须用原版自己的已批准发行/审批/快照/v2 与此相同命令形式核对原任务根，不得拿失败新发行去核对旧版。此处与第 41 行使用相同的固定 release、approval、snapshot、v2 及摘要；只改为保留 verifier，删除 `--extract-new`，把 `--tree` 设为规范任务根。本次测试只验证参数，不运行核对器。

```powershell
# CL286_POST_INSTALL_VERIFY
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\release_tools\verify_release_revision01.py' --release 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_release_reviewed_01' --approval 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\RELEASE_APPROVAL.json' --approval-sha APPROVAL_SHA_FROM_DISPATCH --snapshot 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\SOURCE_REVIEW_CANDIDATE.json' --snapshot-sha cc0cb9633e64b0e194f696147b09eef24aad61f53d34b64988eaf4db4ba6411a --v2 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\BINDINGS_CL286_TRUTH_v2.json' --v2-sha a56f5ac16b18e63dc280e6129c90a448761ce69f7a59b1c188aa6e6244347c1f --tree 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
if ($LASTEXITCODE -ne 0) { throw 'Installed verification failed; do not run any controller command' }
```

**四种模式的精确命令。** 后续派发给出 `FREEZE_SHA_FROM_DISPATCH`、`BINDINGS_V3_SHA_FROM_DISPATCH` 和接续用的 `RUN_ID_FROM_DISPATCH`。下列路径与已核对 config 的 desktop.python、launch.work 一致；真值运行 ID 为 `truth_run_01`，预检接续使用原预检 ID，`--attach`/`--continue` 会按 ID 自动区分。每次重启后仍使用同一控制器绝对路径和原身份；不得把接续改成一个新的默认启动。

```powershell
# CL286_MODE_PREFLIGHT
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py' --freeze-sha FREEZE_SHA_FROM_DISPATCH --bindings-sha BINDINGS_V3_SHA_FROM_DISPATCH --remote-bindings '/home/thsxw/cl131/cl286_noise_controls_execution/BINDINGS_CL286_TRUTH_v3.json' --preflight
# CL286_MODE_TRUTH
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py' --freeze-sha FREEZE_SHA_FROM_DISPATCH --bindings-sha BINDINGS_V3_SHA_FROM_DISPATCH --remote-bindings '/home/thsxw/cl131/cl286_noise_controls_execution/BINDINGS_CL286_TRUTH_v3.json'
# CL286_MODE_ATTACH
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py' --freeze-sha FREEZE_SHA_FROM_DISPATCH --bindings-sha BINDINGS_V3_SHA_FROM_DISPATCH --remote-bindings '/home/thsxw/cl131/cl286_noise_controls_execution/BINDINGS_CL286_TRUTH_v3.json' --attach RUN_ID_FROM_DISPATCH
# CL286_MODE_CONTINUE
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py' --freeze-sha FREEZE_SHA_FROM_DISPATCH --bindings-sha BINDINGS_V3_SHA_FROM_DISPATCH --remote-bindings '/home/thsxw/cl131/cl286_noise_controls_execution/BINDINGS_CL286_TRUTH_v3.json' --continue RUN_ID_FROM_DISPATCH
```

**禁止其他运行副本。** 发行输出目录、验证提取目录、tests、安装历史及任何其他位置的控制器，一律不得对正式日志运行。代码并没有硬编码本生产目录的普遍拒绝开关；错根副本可能读错日志，也可能对同一日志使用另一待补目录，不能依赖其偶然报错来代替这个禁止条款。操作员在运行前核对解析后的控制器路径、任务根、冻结/绑定身份和下项键值，不符即停止。

**运行核对清单。** 不导入控制器，按其第 88–89 行表达式计算：`hashlib.sha256(os.path.normcase(str(Path(r'D:\Codex\2026-10-23\task-5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md').resolve())).encode('utf-8')).hexdigest()[:16]`。本机重算结果为 `bab5f9d644f49b8a`；规范路径为 `d:\codex\2026-10-23\task-5\cl149_seed2_usability_gate\dev_truth_access_log.md`。每次安装、重启与接续记录该键，以及持久待补目录 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\access_log_pending\bab5f9d644f49b8a`。安装不清空它；存在正式待补事务时保留原字节，让同根真值阶段的对账恢复，预检只读并按现有规则停下。

**停止后的操作员回报。** 按 2026-11-20 12:42 裁定，每条“不确定访问”消耗 15 次授权预算中的一个名额。物理打开次数仍为未知，不能为了记预算把 opens 改为 1，也不能把 null 当成 0；该名额不回收，该角色不替换、不补开、不重开。N 为此前消耗预算的访问加上每条不确定访问的一次，停止回报由操作员明确列出相关角色，并使用汇总行 `budget used: N of 15; physical opens: unknown for <roles>`。例如仅 A1 不确定时写 `budget used: 1 of 15; physical opens: unknown for A1`。此为人工回报约定，不改变生产代码、计数器或 15 次预算。

---

完整差异：

```diff
--- aaa43da9/RELEASE_PROCEDURE_AMENDMENT_04.md
+++ revision04/RELEASE_PROCEDURE_AMENDMENT_04.md
@@ -51,11 +51,15 @@
 
 **唯一桌面运行位置。** 控制器固定为 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py`，其解析后的任务根固定为 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution`。预检、真值阶段、`--attach`、`--continue` 以及每次桌面重启后的接续均使用这个绝对路径。代码的 `Path(__file__).resolve().parent.parent` 得到该任务根，`task.parent / 'cl149_seed2_usability_gate' / 'DEV_TRUTH_ACCESS_LOG.md'` 因而恰好指向正式日志 `D:\Codex\2026-10-23\task-5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`；与当前工作目录或控制器会话时间戳无关。不得迁移任务根、日志或其解析目标，不得通过另一副本或新建链接替代这个位置。
 
-**安装顺序。** 先完成上文独立审批、发行核对和全成员提取核对，再执行下列安装命令。操作员确认没有本地控制器正在使用待替换的包；不停止或重启远端运行。对已有运行只准重装其原来同一份冻结、同一份绑定的发行；改变冻结或绑定不能用于接续旧运行，须另行派发。`INSTALL_ID_FROM_DISPATCH` 必须是新目录名，四个 `*_SHA_FROM_DISPATCH` 是后续派发独立给出的 SHA-256，未给齐不得安装。
-
-安装把核对树中的 `amendment04/`（包括生成的 manifest）及 `amendment04_authority/` 放回任务根；把发行目录的冻结记录、v3 绑定、tar 和 RELEASE_INPUTS 放在任务根。桌面绑定副本是待核对、待后续部署的同一份字节，`--remote-bindings` 指向服务器将来安装的相同 v3 文件；本机复制不等于远端部署。每个放置文件均与已核对的源文件及钉住的摘要比对。旧包（包括 tests）、旧依据和被替换的四个根目录文件原样移入本任务 `installation_history/<安装 ID>/`，逐文件验证保留。旧发行目录、核对树、v1/v2 绑定、历史冻结、truth/preflight/controller 会话、报告与日志保持原位。`access_log_pending/` 不属于安装清单：不创建、不替换、不移动、不删除其中任何目录或文件；安装程序也不读正式日志。
-
-以下 PowerShell 命令中的 Python 程序是安装的完整操作，不需要另写安装器。只操作白名单目标，移动前校验解析后的绝对路径仍在任务根内；拒绝包内或路径祖先的重解析点。安装任何一步失败，停止并保留安装历史，不运行控制器。
+**安装前提与工具位置。** 原第 40–41 行的构建和核对命令都是安装前命令；第 41 行的 `--extract-new` 只用于首次创建核对树。先完成原文要求的独立审批、发行核对和全成员提取核对，确认没有其他本地安装、恢复或控制器进程并发使用这些路径。失败后必须运行下方恢复程序且成功，才能再运行任何控制器命令；不得用安装历史中的控制器充当启动器。远端分离进程正在等待时，只准使用该运行原来的同一冻结、同一绑定重新安装，且下方恢复程序须先在本次隔离测试中证明有效。安装和恢复均不停止、不重启、不发信号、不联系远端运行。
+
+首次安装前的原包含 reviewed builder/verifier。安装程序将精确核对过的 verifier 保存在 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\release_tools\verify_release_revision01.py`，固定 SHA-256 `a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4`；以后安装直接复用该副本。已有该文件但摘要不同即在任何写入前停止，不覆盖。后续构建的保留源码/工具根明确为 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\installation_history\FIRST_INSTALL_ID_FROM_DISPATCH\originals`：builder 和 verifier 分别在其 `amendment04\tests\release_revision01.py`、`amendment04\tests\verify_release_revision01.py`。FIRST_INSTALL_ID 是首次归档含 tests 原包的安装 ID，不能猜最新 ID；先核对 builder SHA `133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4` 和上述 verifier SHA。后续构建须有新派发，重新确认该归档根的完整源码、依据、审批和输出位置；不能从不含 tests 的当前运行包推断工具路径，也不能直接照搬第 40 行的旧工具路径。
+
+**暂存、记录、替换。** 六个安装目标是 `amendment04/`、`amendment04_authority/` 及根目录的 `CODE_FREEZE_CL286_AMENDMENT_04.md`、`BINDINGS_CL286_TRUTH_v3.json`、`amendment04_deploy.tar`、`RELEASE_INPUTS.json`。第一步完成全部发行、核对树、摘要、原目标和 verifier 检查。程序逐个对词法路径组件使用不跟随链接的 lstat；仅 FileNotFoundError 代表缺失，任何重解析点（包括悬空项）都拒绝。供应根及全部祖先在 resolve 前检查，随后要求固定规范任务根、固定发行/核对目录和包含关系，明确拒绝 access_log_pending 内的目标。普通缺失根文件仍可安装。操作期间需保持这些路径无并发改动；程序不是对恶意并发替换路径的锁定协议。
+
+第二步在 `installation_history/<ID>/staging/` 复制全部新内容，逐一检查完整文件/目录集合与 SHA 并 fsync 文件，未成功前不移动生产目标。开始暂存前先持久保存只读用途的 `ORIGINAL_STATE.json`，记录六目标的原存在性、类型、全部文件摘要和目录集合；这不是开始移动的许可。暂存成功后才发布并 fsync `JOURNAL.json`，记录原状态、预期新状态、每项目标 moved_out/moved_in 和下一步 intent；首次 rename 前它必须存在。原目标逐一移到 `originals/`，对应暂存目标逐一移回规范位置；每次 rename 前写 intent、之后更新结果，更新以临时文件 flush/fsync 后原子替换。最终写 `INSTALLED_FILES.json` 并将日志标记 installed。已核对 verifier 也先复制到本安装历史并核对/同步，日志发布后、六目标首次 rename 前放到 release_tools。
+
+安装 ID 必须新建；四个摘要占位符必须来自后续独立派发。旧发行/核对树、v1/v2、运行记录和报告保留原位；旧六目标保存在本次 originals 中。`access_log_pending/` 与正式日志完全不属于安装/恢复清单，不创建、替换、移动、删除或读取其中内容。v3 本机副本不代表远端部署。
 
 ```powershell
 $TaskRoot = 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
@@ -68,92 +72,391 @@
 $BindingsV3Sha = 'BINDINGS_V3_SHA_FROM_DISPATCH'
 @'
 # CL286_INSTALL_SEQUENCE_BEGIN
-import hashlib, json, os, re, shutil, sys
-from pathlib import Path
-
-task, release, tree = [Path(v).resolve(strict=True) for v in sys.argv[1:4]]
+import hashlib, json, os, re, shutil, stat, sys
+from pathlib import Path, PurePosixPath
+
+CANONICAL_TASK = r'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
+VERIFIER_SHA = 'a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4'
+NAMES = ['amendment04', 'amendment04_authority', 'CODE_FREEZE_CL286_AMENDMENT_04.md',
+         'BINDINGS_CL286_TRUTH_v3.json', 'amendment04_deploy.tar', 'RELEASE_INPUTS.json']
+
+def require(ok, message):
+    if not ok:
+        raise ValueError(message)
+
+def lexical(value):
+    path = Path(value)
+    require(path.is_absolute() and '..' not in path.parts, 'absolute lexical path required: ' + str(path))
+    for part in list(reversed(path.parents)) + [path]:
+        try:
+            info = part.lstat()
+        except FileNotFoundError:
+            continue
+        require(not (getattr(info, 'st_file_attributes', 0) & 1024) and not stat.S_ISLNK(info.st_mode),
+                'reparse entry: ' + str(part))
+    return path
+
+raw_task = lexical(sys.argv[1])
+canonical = lexical(CANONICAL_TASK).resolve(strict=True)
+task = raw_task.resolve(strict=True)
+require(task == canonical and task.is_dir(), 'noncanonical task root')
+pending = task / 'access_log_pending'
+
+def safe(value):
+    path = lexical(value)
+    resolved = path.resolve(strict=False)
+    require(resolved != task and resolved.is_relative_to(task), 'outside task: ' + str(path))
+    require(resolved != pending and not resolved.is_relative_to(pending), 'pending destination forbidden')
+    return path
+
+def present(path):
+    safe(path)
+    try:
+        return path.lstat()
+    except FileNotFoundError:
+        return None
+
+def sha(path):
+    safe(path)
+    return hashlib.sha256(path.read_bytes()).hexdigest()
+
+def snapshot(path):
+    info = present(path)
+    if info is None:
+        return dict(exists=False)
+    if stat.S_ISREG(info.st_mode):
+        return dict(exists=True, kind='file', sha256=sha(path))
+    require(stat.S_ISDIR(info.st_mode), 'not a regular target: ' + str(path))
+    files, directories = {}, []
+    def walk(directory):
+        for child in sorted(directory.iterdir()):
+            item = present(child)
+            require(item is not None, 'entry disappeared')
+            relative = child.relative_to(path).as_posix()
+            if stat.S_ISDIR(item.st_mode):
+                directories.append(relative)
+                walk(child)
+            else:
+                require(stat.S_ISREG(item.st_mode), 'not a regular file')
+                files[relative] = sha(child)
+    walk(path)
+    return dict(exists=True, kind='directory', files=files, directories=sorted(directories))
+
+def durable(path, value):
+    safe(path)
+    temporary = safe(path.with_name(path.name + '.writing'))
+    with temporary.open('wb') as stream:
+        stream.write((json.dumps(value, sort_keys=True, indent=2) + '\n').encode('utf-8'))
+        stream.flush()
+        os.fsync(stream.fileno())
+    os.replace(temporary, path)
+
+def sync_files(path):
+    state = snapshot(path)
+    paths = [path] if state['kind'] == 'file' else [path / name for name in state['files']]
+    for member in paths:
+        with safe(member).open('r+b') as stream:
+            os.fsync(stream.fileno())
+
+def tag_path(tag):
+    require(re.fullmatch(r'[A-Za-z0-9_-]+', tag), 'invalid installation ID')
+    return safe(task / 'installation_history' / tag)
+
+require(len(sys.argv) == 9, 'task release tree ID inputs manifest freeze bindings required')
+release = lexical(sys.argv[2]).resolve(strict=True)
+tree = lexical(sys.argv[3]).resolve(strict=True)
+safe(release); safe(tree)
+require(release == task / 'amendment04_release_reviewed_01', 'unexpected reviewed release root')
+require(tree == task / 'amendment04_release_verify_01', 'unexpected verified tree root')
 tag, inputs_sha, manifest_sha, freeze_sha, bindings_sha = sys.argv[4:9]
-assert re.fullmatch(r'[A-Za-z0-9_-]+', tag), 'invalid installation ID'
-assert all(re.fullmatch(r'[0-9a-f]{64}', v) for v in (inputs_sha, manifest_sha, freeze_sha, bindings_sha)), 'dispatch SHA required'
-assert release.is_relative_to(task) and tree.is_relative_to(task)
-assert release != tree and release != task and tree != task
-def sha(path):
-    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
-def within(path):
-    path = Path(path)
-    assert path.resolve().is_relative_to(task) and path.resolve() != task, str(path)
-    current = path
-    while current != task:
-        if current.exists():
-            assert not (current.lstat().st_file_attributes & 1024), 'reparse point: ' + str(current)
-        current = current.parent
-    return path
-def files(directory):
-    result = {}
-    for path in directory.rglob('*'):
-        within(path)
-        if path.is_file():
-            result[path.relative_to(directory).as_posix()] = sha(path)
-    return result
-for directory in (release, tree):
-    within(directory)
-inputs_path = release / 'RELEASE_INPUTS.json'
-assert sha(inputs_path) == inputs_sha
-inputs = json.loads(inputs_path.read_bytes())
+require(all(re.fullmatch(r'[0-9a-f]{64}', v) for v in (inputs_sha, manifest_sha, freeze_sha, bindings_sha)), 'dispatch SHA required')
+history = tag_path(tag)
+require(present(history) is None, 'installation ID already exists; restore it before using a new ID')
+history_root = safe(task / 'installation_history')
+if present(history_root) is not None:
+    for old in history_root.iterdir():
+        safe(old)
+        plan_path = safe(old / 'ORIGINAL_STATE.json')
+        if present(plan_path) is not None:
+            journal_path = safe(old / 'JOURNAL.json')
+            require(present(journal_path) is not None, 'unfinished installation: ' + old.name)
+            prior = json.loads(journal_path.read_bytes())
+            require(prior.get('phase') in ('installed', 'restored'), 'restore unfinished installation: ' + old.name)
+
+# All source, digest, target and tool guards finish before any mutation.
+require(sha(release / 'RELEASE_INPUTS.json') == inputs_sha, 'release inputs SHA')
+inputs = json.loads((release / 'RELEASE_INPUTS.json').read_bytes())
 members = inputs['members']
-assert members and members.get('amendment04/manifest.json') == manifest_sha
-assert inputs['freeze_identity']['manifest_sha256'] == manifest_sha
+require(isinstance(members, dict) and members, 'empty members')
+for name, digest in members.items():
+    parts = PurePosixPath(name).parts
+    require(parts and parts[0] in NAMES[:2] and len(parts) > 1 and '..' not in parts
+            and '\\' not in name and ':' not in name and not name.startswith('/')
+            and PurePosixPath(name).as_posix() == name, 'invalid member')
+    require(re.fullmatch(r'[0-9a-f]{64}', digest), 'invalid member SHA')
+require(members.get('amendment04/manifest.json') == manifest_sha, 'manifest member SHA')
+require(inputs['freeze_identity']['manifest_sha256'] == manifest_sha, 'manifest identity SHA')
+new = {}
 observed = {}
-for name in ('amendment04', 'amendment04_authority'):
-    for relative, digest in files(tree / name).items():
-        observed[name + '/' + relative] = digest
-assert observed == members, 'verified member set/bytes differ'
-assert sha(release / 'manifest.json') == manifest_sha
-root_files = {
-    'CODE_FREEZE_CL286_AMENDMENT_04.md': freeze_sha,
-    'BINDINGS_CL286_TRUTH_v3.json': bindings_sha,
-    'amendment04_deploy.tar': inputs['freeze_identity']['package_sha256'],
-    'RELEASE_INPUTS.json': inputs_sha,
-}
-for name, digest in root_files.items():
-    assert sha(within(release / name)) == digest, name
-history = within(task / 'installation_history' / tag)
-assert not history.exists(), 'installation history already exists'
-names = ['amendment04', 'amendment04_authority'] + list(root_files)
-assert 'access_log_pending' not in names
-before = {}
-for name in names:
-    target = within(task / name)
-    within(history / name)
-    if target.exists():
-        before[name] = files(target) if target.is_dir() else sha(target)
+for name in NAMES[:2]:
+    new[name] = snapshot(tree / name)
+    require(new[name].get('kind') == 'directory', 'missing package tree')
+    observed.update({name + '/' + k: v for k, v in new[name]['files'].items()})
+require(observed == members, 'verified member set/bytes differ')
+require(sha(release / 'manifest.json') == manifest_sha, 'release manifest SHA')
+roots = dict(zip(NAMES[2:], (freeze_sha, bindings_sha, inputs['freeze_identity']['package_sha256'], inputs_sha)))
+for name, digest in roots.items():
+    new[name] = snapshot(release / name)
+    require(new[name] == dict(exists=True, kind='file', sha256=digest), 'root file SHA: ' + name)
+before = {name: snapshot(task / name) for name in NAMES}
+stable = safe(task / 'release_tools' / 'verify_release_revision01.py')
+source_tool = stable if present(stable) is not None else safe(task / 'amendment04/tests/verify_release_revision01.py')
+require(snapshot(source_tool) == dict(exists=True, kind='file', sha256=VERIFIER_SHA), 'reviewed verifier SHA differs')
+for name in NAMES:
+    for folder in ('staging', 'originals', 'interrupted_new'):
+        safe(history / folder / name)
+
 history.mkdir(parents=True)
-for name in names:
-    target = within(task / name)
-    saved = within(history / name)
-    if target.exists():
-        target.rename(saved)
-        actual = files(saved) if saved.is_dir() else sha(saved)
-        assert actual == before[name], 'old bytes not preserved: ' + name
-for name in ('amendment04', 'amendment04_authority'):
-    shutil.copytree(tree / name, within(task / name))
-for name in root_files:
-    shutil.copyfile(release / name, within(task / name))
-placed = {name: sha(within(task / name)) for name in members}
-assert placed == members, 'installed package differs from verified tree'
-for name, digest in root_files.items():
-    assert sha(task / name) == digest == sha(release / name), name
-record = dict(task_root=str(task), verified_members=placed,
-              root_files=root_files, preserved_before=before,
-              pending_directory_touched=False)
-(history / 'INSTALLED_FILES.json').write_bytes((json.dumps(record, sort_keys=True, indent=2) + '\n').encode())
+plan = dict(version=1, task_root=str(task), installation_id=tag, before=before, new=new)
+# This immutable pre-staging inventory permits recovery if staging dies before JOURNAL exists.
+durable(history / 'ORIGINAL_STATE.json', plan)
+stage = safe(history / 'staging'); stage.mkdir()
+for name in NAMES:
+    destination = safe(stage / name)
+    if name in NAMES[:2]:
+        shutil.copytree(tree / name, destination)
+    else:
+        shutil.copyfile(release / name, destination)
+    require(snapshot(destination) == new[name], 'staged bytes differ: ' + name)
+    sync_files(destination)
+require({name: snapshot(task / name) for name in NAMES} == before, 'production changed while staging')
+if present(stable) is None:
+    temporary_tool = safe(history / 'reviewed_verifier.py')
+    shutil.copyfile(source_tool, temporary_tool)
+    require(sha(temporary_tool) == VERIFIER_SHA, 'copied verifier SHA')
+    sync_files(temporary_tool)
+(history / 'originals').mkdir()
+(history / 'interrupted_new').mkdir()
+journal = dict(plan, phase='staged', intent=None,
+               targets={n: dict(moved_out=False, moved_in=False, restored=False) for n in NAMES})
+durable(history / 'JOURNAL.json', journal)
+if present(stable) is None:
+    stable.parent.mkdir(parents=True, exist_ok=True)
+    # Windows rename refuses to overwrite an existing destination.
+    os.rename(temporary_tool, stable)
+require(sha(stable) == VERIFIER_SHA, 'stable verifier SHA')
+for name in NAMES:
+    target = safe(task / name)
+    archived = safe(history / 'originals' / name)
+    require(snapshot(target) == before[name], 'target changed before rename: ' + name)
+    if before[name]['exists']:
+        journal.update(phase='installing', intent=dict(action='move_out', target=name))
+        durable(history / 'JOURNAL.json', journal)
+        target.rename(archived)
+        journal['targets'][name]['moved_out'] = True
+        journal['intent'] = None
+        durable(history / 'JOURNAL.json', journal)
+        require(snapshot(archived) == before[name], 'archived bytes differ')
+    journal.update(phase='installing', intent=dict(action='move_in', target=name))
+    durable(history / 'JOURNAL.json', journal)
+    safe(stage / name).rename(target)
+    journal['targets'][name]['moved_in'] = True
+    journal['intent'] = None
+    durable(history / 'JOURNAL.json', journal)
+    require(snapshot(target) == new[name], 'installed bytes differ')
+require({name: snapshot(task / name) for name in NAMES} == new, 'installed set/bytes differ')
+durable(history / 'INSTALLED_FILES.json', dict(task_root=str(task), verified_members=members,
+        root_files=roots, preserved_before=before, installed=new, verifier_sha256=sha(stable)))
+journal.update(phase='installed', intent=None)
+durable(history / 'JOURNAL.json', journal)
 print(json.dumps(dict(installed=True, record=str(history / 'INSTALLED_FILES.json'))))
 # CL286_INSTALL_SEQUENCE_END
 '@ | & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B - $TaskRoot $ReviewedRelease $VerifiedTree $InstallId $ReleaseInputsSha $ManifestSha $FreezeSha $BindingsV3Sha
-if ($LASTEXITCODE -ne 0) { throw 'Installation failed; do not run controller' }
-```
-
-安装后运行的包就是任务根下的 `amendment04/`，不是发行输出或核对副本。旧 tests 被保存在安装历史中，不进入新运行包。上文 verifier 的 `--tree` 完整成员检查对应无额外文件的核对树；安装脚本再逐一对照同一成员表和四个根文件，并记录 `INSTALLED_FILES.json`，不是把核对成功当成安装完成。
+if ($LASTEXITCODE -ne 0) { throw 'Installation failed; run restore successfully before any controller command' }
+```
+
+**失败后的恢复。** 使用失败那次的安装 ID。恢复先检查原始清单及日志的一致性，并检查所有实际目标/归档。若暂存中断而 JOURNAL 尚未发布，程序先确认六个生产目标仍与 ORIGINAL_STATE 完全一致，再据它建立恢复日志；此时没有开始过生产 rename。若已移动，按归档和实际目标核对 rename 是否已生效，不能仅信最后一次已提交的布尔值。把任何已放入的完整或部分新目标保留在同次历史的 `interrupted_new/`，将已归档原件移回，未移动过的原件保持原位，并逐一验证六目标的原存在性、原文件字节摘要及目录集合。保留暂存残片、原始清单及日志供审查，不清理 pending 或日志。恢复自己的每一步也先持久记 intent、再 rename、再更新；中断后可重新执行相同恢复命令，已完成的再次执行只核对、不改文件。没有开始暂存的极早中断也不触碰生产目标。恢复完成前禁止换 ID 绕过未完成安装；恢复成功后才可用新 ID 重试。
+
+```powershell
+$TaskRoot = 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
+$InstallId = 'FAILED_INSTALL_ID_FROM_DISPATCH'
+@'
+# CL286_RESTORE_SEQUENCE_BEGIN
+import hashlib, json, os, re, shutil, stat, sys
+from pathlib import Path, PurePosixPath
+
+CANONICAL_TASK = r'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
+VERIFIER_SHA = 'a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4'
+NAMES = ['amendment04', 'amendment04_authority', 'CODE_FREEZE_CL286_AMENDMENT_04.md',
+         'BINDINGS_CL286_TRUTH_v3.json', 'amendment04_deploy.tar', 'RELEASE_INPUTS.json']
+
+def require(ok, message):
+    if not ok:
+        raise ValueError(message)
+
+def lexical(value):
+    path = Path(value)
+    require(path.is_absolute() and '..' not in path.parts, 'absolute lexical path required: ' + str(path))
+    for part in list(reversed(path.parents)) + [path]:
+        try:
+            info = part.lstat()
+        except FileNotFoundError:
+            continue
+        require(not (getattr(info, 'st_file_attributes', 0) & 1024) and not stat.S_ISLNK(info.st_mode),
+                'reparse entry: ' + str(part))
+    return path
+
+raw_task = lexical(sys.argv[1])
+canonical = lexical(CANONICAL_TASK).resolve(strict=True)
+task = raw_task.resolve(strict=True)
+require(task == canonical and task.is_dir(), 'noncanonical task root')
+pending = task / 'access_log_pending'
+
+def safe(value):
+    path = lexical(value)
+    resolved = path.resolve(strict=False)
+    require(resolved != task and resolved.is_relative_to(task), 'outside task: ' + str(path))
+    require(resolved != pending and not resolved.is_relative_to(pending), 'pending destination forbidden')
+    return path
+
+def present(path):
+    safe(path)
+    try:
+        return path.lstat()
+    except FileNotFoundError:
+        return None
+
+def sha(path):
+    safe(path)
+    return hashlib.sha256(path.read_bytes()).hexdigest()
+
+def snapshot(path):
+    info = present(path)
+    if info is None:
+        return dict(exists=False)
+    if stat.S_ISREG(info.st_mode):
+        return dict(exists=True, kind='file', sha256=sha(path))
+    require(stat.S_ISDIR(info.st_mode), 'not a regular target: ' + str(path))
+    files, directories = {}, []
+    def walk(directory):
+        for child in sorted(directory.iterdir()):
+            item = present(child)
+            require(item is not None, 'entry disappeared')
+            relative = child.relative_to(path).as_posix()
+            if stat.S_ISDIR(item.st_mode):
+                directories.append(relative)
+                walk(child)
+            else:
+                require(stat.S_ISREG(item.st_mode), 'not a regular file')
+                files[relative] = sha(child)
+    walk(path)
+    return dict(exists=True, kind='directory', files=files, directories=sorted(directories))
+
+def durable(path, value):
+    safe(path)
+    temporary = safe(path.with_name(path.name + '.writing'))
+    with temporary.open('wb') as stream:
+        stream.write((json.dumps(value, sort_keys=True, indent=2) + '\n').encode('utf-8'))
+        stream.flush()
+        os.fsync(stream.fileno())
+    os.replace(temporary, path)
+
+def sync_files(path):
+    state = snapshot(path)
+    paths = [path] if state['kind'] == 'file' else [path / name for name in state['files']]
+    for member in paths:
+        with safe(member).open('r+b') as stream:
+            os.fsync(stream.fileno())
+
+def tag_path(tag):
+    require(re.fullmatch(r'[A-Za-z0-9_-]+', tag), 'invalid installation ID')
+    return safe(task / 'installation_history' / tag)
+
+require(len(sys.argv) == 3, 'task installation-ID required')
+tag = sys.argv[2]
+history = tag_path(tag)
+require(present(history) is not None, 'installation history missing')
+plan_path = safe(history / 'ORIGINAL_STATE.json')
+if present(plan_path) is None:
+    # No stage/rename can precede publication of ORIGINAL_STATE.
+    require(all(p.name == 'ORIGINAL_STATE.json.writing' for p in history.iterdir()), 'missing original inventory')
+    print(json.dumps(dict(restored=True, no_installation_started=True)))
+    sys.exit(0)
+plan = json.loads(plan_path.read_bytes())
+require(plan['version'] == 1 and plan['task_root'] == str(task) and plan['installation_id'] == tag, 'wrong original inventory')
+require(set(plan['before']) == set(NAMES) == set(plan['new']), 'wrong target set')
+before = plan['before']
+journal_path = safe(history / 'JOURNAL.json')
+if present(journal_path) is None:
+    # Staging was interrupted. No production rename is possible before durable JOURNAL.
+    require({n: snapshot(task / n) for n in NAMES} == before, 'unjournaled production change')
+    journal = dict(plan, phase='staging_interrupted', intent=None,
+                   targets={n: dict(moved_out=False, moved_in=False, restored=False) for n in NAMES})
+else:
+    journal = json.loads(journal_path.read_bytes())
+    require(all(journal[k] == plan[k] for k in plan), 'journal/inventory mismatch')
+    require(set(journal['targets']) == set(NAMES), 'journal target set')
+
+# Validate every path/tree before restore mutations; reconcile an interrupted rename
+# from the actual archive/target locations, not just the last committed boolean.
+for name in NAMES:
+    archived = safe(history / 'originals' / name)
+    actual = snapshot(archived)
+    target_state = snapshot(task / name)
+    snapshot(history / 'interrupted_new' / name)
+    if actual['exists']:
+        require(before[name]['exists'] and actual == before[name], 'original archive differs: ' + name)
+    elif before[name]['exists']:
+        require(target_state == before[name], 'original absent from both places: ' + name)
+    if actual['exists'] or not before[name]['exists']:
+        require(not (target_state['exists'] and present(history / 'interrupted_new' / name) is not None), 'preserved-new destination occupied')
+if journal['phase'] == 'restored':
+    require({n: snapshot(task / n) for n in NAMES} == before, 'restored state changed')
+    print(json.dumps(dict(restored=True, already_restored=True)))
+    sys.exit(0)
+safe(history / 'interrupted_new').mkdir(exist_ok=True)
+journal.update(phase='restoring', intent=None)
+durable(journal_path, journal)
+for name in NAMES:
+    target = safe(task / name)
+    archived = safe(history / 'originals' / name)
+    preserved = safe(history / 'interrupted_new' / name)
+    has_original = present(archived) is not None
+    if has_original or not before[name]['exists']:
+        if present(target) is not None:
+            journal['intent'] = dict(action='preserve_new', target=name)
+            durable(journal_path, journal)
+            target.rename(preserved)
+            journal['targets'][name]['moved_in'] = False
+            journal['intent'] = None
+            durable(journal_path, journal)
+        if has_original:
+            journal['intent'] = dict(action='restore_original', target=name)
+            durable(journal_path, journal)
+            archived.rename(target)
+            journal['targets'][name]['moved_out'] = False
+            journal['intent'] = None
+            durable(journal_path, journal)
+    require(snapshot(target) == before[name], 'restored bytes differ: ' + name)
+    journal['targets'][name].update(moved_out=False, moved_in=False, restored=True)
+    durable(journal_path, journal)
+require({n: snapshot(task / n) for n in NAMES} == before, 'final restored state differs')
+durable(history / 'RESTORED_FILES.json', dict(restored=before, original_inventory_sha256=sha(plan_path)))
+journal.update(phase='restored', intent=None)
+durable(journal_path, journal)
+print(json.dumps(dict(restored=True, record=str(history / 'RESTORED_FILES.json'))))
+# CL286_RESTORE_SEQUENCE_END
+'@ | & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B - $TaskRoot $InstallId
+if ($LASTEXITCODE -ne 0) { throw 'Restore failed; do not run any controller command' }
+```
+
+**安装后独立核对。** 安装成功且下列核对成功后，才可运行后面的任何控制器命令。若是失败恢复到原版，则须用原版自己的已批准发行/审批/快照/v2 与此相同命令形式核对原任务根，不得拿失败新发行去核对旧版。此处与第 41 行使用相同的固定 release、approval、snapshot、v2 及摘要；只改为保留 verifier，删除 `--extract-new`，把 `--tree` 设为规范任务根。本次测试只验证参数，不运行核对器。
+
+```powershell
+# CL286_POST_INSTALL_VERIFY
+& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\release_tools\verify_release_revision01.py' --release 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_release_reviewed_01' --approval 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\RELEASE_APPROVAL.json' --approval-sha APPROVAL_SHA_FROM_DISPATCH --snapshot 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\SOURCE_REVIEW_CANDIDATE.json' --snapshot-sha cc0cb9633e64b0e194f696147b09eef24aad61f53d34b64988eaf4db4ba6411a --v2 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\BINDINGS_CL286_TRUTH_v2.json' --v2-sha a56f5ac16b18e63dc280e6129c90a448761ce69f7a59b1c188aa6e6244347c1f --tree 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
+if ($LASTEXITCODE -ne 0) { throw 'Installed verification failed; do not run any controller command' }
+```
 
 **四种模式的精确命令。** 后续派发给出 `FREEZE_SHA_FROM_DISPATCH`、`BINDINGS_V3_SHA_FROM_DISPATCH` 和接续用的 `RUN_ID_FROM_DISPATCH`。下列路径与已核对 config 的 desktop.python、launch.work 一致；真值运行 ID 为 `truth_run_01`，预检接续使用原预检 ID，`--attach`/`--continue` 会按 ID 自动区分。每次重启后仍使用同一控制器绝对路径和原身份；不得把接续改成一个新的默认启动。
```

## 3. 测试、结果和未完成项

运行命令（共三次尝试；没有运行已有继承套件、builder 或 verifier）：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\tests\revision04_install.py'
```

测试 SHA-256：`e1d05b2d7578384e395f2033590499ba00df0686a7295e92306402fe00cbba57`。允许修改的 runtime 测试 SHA-256：`53de021ff0deb7970fe5a23669c77c74d18f2b8bb70932fd41e0acb7eb154c7f`。

| 尝试 | 完成断言 | 通过 / 未通过 | 停止原因 | 证据 |
|---|---:|---|---|---|
| 1 | 14 | 13 / 1 | Windows fsync 只读描述符 EBADF；已修正 | `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\revision04_fixture\previous_attempts\attempt_01\results.json`；SHA `982b1cc081408f1538b4430371061c6c7766e33366991f98ed5e195fe5122bd3` |
| 2 | 42 | 41 / 1 | 隔离路径长度限制；已缩短测试路径 | `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\revision04_fixture\previous_attempts\attempt_02\results.json`；SHA `03b20c2335a068190c9907c3f23d7acb51245766fca2292cba9c54c72a1f6c5d` |
| 3 | 251 | 251 / 0 | WinError 1314；按派发停止，未重试 | `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\revision04_fixture\results.json`；SHA `f7267ddc6b304d3809b710ba4f9c3407de862c0a1b49d7f38b469719e928bb22` |

最终 `results.json` 的 `passed` 为 **false**：251 条已经完成的断言全部通过，但其后发生链接创建权限异常。这不是全套通过。最终结果：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\revision04_fixture\results.json`，SHA-256 `f7267ddc6b304d3809b710ba4f9c3407de862c0a1b49d7f38b469719e928bb22`。每个子进程的输入、程序摘要、标准输出、错误输出、退出码及故障到达记录保留在对应 `operation_*` 目录。

最终尝试完成了：正常安装；普通根文件原先缺失；首次 rename 后、第三次 rename 后、首个暂存目标移入后但日志更新前、暂存复制写到一半时中断；各次恢复六目标、再次恢复不改任何任务/历史文件或成员；四个安装中断分别恢复后使用新 ID 安装成功；恢复自己在保存新目标后、移回原件后再次中断并接续成功。每个已完成情景/阶段分别核对 pending 与一次性日志字节相同。安装后核对命令参数与原安装前命令逐项比较，不执行核对器。

未完成的要求：悬空文件链接的拒绝；供应根链接的拒绝；供应根祖先链接的拒绝。异常发生在构造第一个链接时，尚未进入该案例的安装程序，因此没有“链接案例通过”证据。代码中安排在其后的发行根链接、冲突 verifier、错误钉住摘要，以及更新后的 runtime 恢复主入口也未执行。没有把这些标记为 PASS。

前两次尝试的处理：第一次发现 Windows 对只读文件描述符执行 fsync 返回 `EBADF`，将暂存副本同步时的打开模式改为 `r+b`；第二次长隔离路径触及本机路径长度限制，将测试内部 site/task 名缩短为 `s/t`。这两项修改之后才进行了第三次尝试。失败证据在 fixture 内归档，未删除。遇到明确要求停止的 WinError 1314 后没有再修改或重跑。

### 替换范围与零打开结论（finding 25）

安装测试直接从程序文本提取两个 marked Python 程序；唯一文本参数化是将 `CANONICAL_TASK` 常量替换为一次性规范根，并传入合成路径与摘要。测试通过包装 Path.rename，在实际 rename 完成、后续日志尚未更新时终止子进程；复制故障写出半段字节并 flush/fsync 后终止。恢复程序本身未替换，正常运行与恢复逻辑来自文档原文。合成 metadata/tar 占位内容不构成正式发行，核对器文件只复制和计算摘要，未执行。

`revision03_runtime_root.py` 的说明已纠正：它把 `cl286_runtime.Access.acquire` 替换成计数并立即失败的 tripwire；把 `subprocess.run` 换成纯元数据响应；把 `subprocess.Popen` 换成禁止真实外部子进程的失败函数；continue 的远端“不重开不确定 A1”拒绝由 fixture 提供，并非执行真实远端判断。其日志、参数解析、恢复和 acknowledgement 路径仍使用生产函数。**零打开结果仅是本地控制器覆盖，不能证明远端 no-reopen 逻辑。** 本次第三次尝试在调用该 runtime 测试主入口前已停下，故本回报不声称新程序通过了 attach/continue 恢复测试；此前修订 03 的证据只对应此前版本。

### 最终尝试：每条已完成断言

PASS 表示实际值与期望值相同；完整实际值、期望值、原目标和恢复目标摘要均在最终 results.json 中。没有为未执行项补造断言。

| # | 用例 | 断言 | 结果 |
|---:|---|---|---|
| 1 | verification command | native interpreter retained | PASS |
| 2 | verification command | stable verifier exact absolute path | PASS |
| 3 | verification command | extract-new omitted | PASS |
| 4 | verification command | tree is canonical task root | PASS |
| 5 | verification command | --release unchanged from pre-install | PASS |
| 6 | verification command | --approval unchanged from pre-install | PASS |
| 7 | verification command | --approval-sha unchanged from pre-install | PASS |
| 8 | verification command | --snapshot unchanged from pre-install | PASS |
| 9 | verification command | --snapshot-sha unchanged from pre-install | PASS |
| 10 | verification command | --v2 unchanged from pre-install | PASS |
| 11 | verification command | --v2-sha unchanged from pre-install | PASS |
| 12 | verification command | exact supported arguments only | PASS |
| 13 | verification command | verifier was not executed | PASS |
| 14 | success | installation succeeds | PASS |
| 15 | success | installed exact target amendment04 | PASS |
| 16 | success | installed exact target amendment04_authority | PASS |
| 17 | success | installed exact target CODE_FREEZE_CL286_AMENDMENT_04.md | PASS |
| 18 | success | installed exact target BINDINGS_CL286_TRUTH_v3.json | PASS |
| 19 | success | installed exact target amendment04_deploy.tar | PASS |
| 20 | success | installed exact target RELEASE_INPUTS.json | PASS |
| 21 | success | journal final installed phase | PASS |
| 22 | success | all moved-in flags committed | PASS |
| 23 | success | stable verifier has reviewed SHA | PASS |
| 24 | success | final installation record exists | PASS |
| 25 | success/installed | pending directory byte-identical | PASS |
| 26 | success/installed | disposable log byte-identical | PASS |
| 27 | success | restore succeeds | PASS |
| 28 | success | journal original state matches pre-install snapshot | PASS |
| 29 | success | restored exact original amendment04 | PASS |
| 30 | success | restored exact original amendment04_authority | PASS |
| 31 | success | restored exact original CODE_FREEZE_CL286_AMENDMENT_04.md | PASS |
| 32 | success | restored exact original BINDINGS_CL286_TRUTH_v3.json | PASS |
| 33 | success | restored exact original amendment04_deploy.tar | PASS |
| 34 | success | restored exact original RELEASE_INPUTS.json | PASS |
| 35 | success | journal restored phase | PASS |
| 36 | success/restored | pending directory byte-identical | PASS |
| 37 | success/restored | disposable log byte-identical | PASS |
| 38 | success | second restore succeeds | PASS |
| 39 | success | second restore changes no task/history bytes or member set | PASS |
| 40 | success/second_restore | pending directory byte-identical | PASS |
| 41 | success/second_restore | disposable log byte-identical | PASS |
| 42 | missing_ordinary_root_file | installation succeeds | PASS |
| 43 | missing_ordinary_root_file | installed exact target amendment04 | PASS |
| 44 | missing_ordinary_root_file | installed exact target amendment04_authority | PASS |
| 45 | missing_ordinary_root_file | installed exact target CODE_FREEZE_CL286_AMENDMENT_04.md | PASS |
| 46 | missing_ordinary_root_file | installed exact target BINDINGS_CL286_TRUTH_v3.json | PASS |
| 47 | missing_ordinary_root_file | installed exact target amendment04_deploy.tar | PASS |
| 48 | missing_ordinary_root_file | installed exact target RELEASE_INPUTS.json | PASS |
| 49 | missing_ordinary_root_file | journal final installed phase | PASS |
| 50 | missing_ordinary_root_file | all moved-in flags committed | PASS |
| 51 | missing_ordinary_root_file | stable verifier has reviewed SHA | PASS |
| 52 | missing_ordinary_root_file | final installation record exists | PASS |
| 53 | missing_ordinary_root_file/installed | pending directory byte-identical | PASS |
| 54 | missing_ordinary_root_file/installed | disposable log byte-identical | PASS |
| 55 | missing_ordinary_root_file | restore succeeds | PASS |
| 56 | missing_ordinary_root_file | journal original state matches pre-install snapshot | PASS |
| 57 | missing_ordinary_root_file | restored exact original amendment04 | PASS |
| 58 | missing_ordinary_root_file | restored exact original amendment04_authority | PASS |
| 59 | missing_ordinary_root_file | restored exact original CODE_FREEZE_CL286_AMENDMENT_04.md | PASS |
| 60 | missing_ordinary_root_file | restored exact original BINDINGS_CL286_TRUTH_v3.json | PASS |
| 61 | missing_ordinary_root_file | restored exact original amendment04_deploy.tar | PASS |
| 62 | missing_ordinary_root_file | restored exact original RELEASE_INPUTS.json | PASS |
| 63 | missing_ordinary_root_file | journal restored phase | PASS |
| 64 | missing_ordinary_root_file/restored | pending directory byte-identical | PASS |
| 65 | missing_ordinary_root_file/restored | disposable log byte-identical | PASS |
| 66 | missing_ordinary_root_file | second restore succeeds | PASS |
| 67 | missing_ordinary_root_file | second restore changes no task/history bytes or member set | PASS |
| 68 | missing_ordinary_root_file/second_restore | pending directory byte-identical | PASS |
| 69 | missing_ordinary_root_file/second_restore | disposable log byte-identical | PASS |
| 70 | after_first_rename | requested interruption was reached | PASS |
| 71 | after_first_rename | durable pre-staging original snapshot retained | PASS |
| 72 | after_first_rename | flushed intent survives interrupted rename | PASS |
| 73 | after_first_rename | journal records every original target | PASS |
| 74 | after_first_rename/interrupted | pending directory byte-identical | PASS |
| 75 | after_first_rename/interrupted | disposable log byte-identical | PASS |
| 76 | after_first_rename | new ID blocked until recovery | PASS |
| 77 | after_first_rename | blocked retry performs no mutation | PASS |
| 78 | after_first_rename | restore succeeds | PASS |
| 79 | after_first_rename | journal original state matches pre-install snapshot | PASS |
| 80 | after_first_rename | restored exact original amendment04 | PASS |
| 81 | after_first_rename | restored exact original amendment04_authority | PASS |
| 82 | after_first_rename | restored exact original CODE_FREEZE_CL286_AMENDMENT_04.md | PASS |
| 83 | after_first_rename | restored exact original BINDINGS_CL286_TRUTH_v3.json | PASS |
| 84 | after_first_rename | restored exact original amendment04_deploy.tar | PASS |
| 85 | after_first_rename | restored exact original RELEASE_INPUTS.json | PASS |
| 86 | after_first_rename | journal restored phase | PASS |
| 87 | after_first_rename/restored | pending directory byte-identical | PASS |
| 88 | after_first_rename/restored | disposable log byte-identical | PASS |
| 89 | after_first_rename | second restore succeeds | PASS |
| 90 | after_first_rename | second restore changes no task/history bytes or member set | PASS |
| 91 | after_first_rename/second_restore | pending directory byte-identical | PASS |
| 92 | after_first_rename/second_restore | disposable log byte-identical | PASS |
| 93 | after_first_rename | fresh installation after restoration succeeds | PASS |
| 94 | after_first_rename/fresh | installed exact target amendment04 | PASS |
| 95 | after_first_rename/fresh | installed exact target amendment04_authority | PASS |
| 96 | after_first_rename/fresh | installed exact target CODE_FREEZE_CL286_AMENDMENT_04.md | PASS |
| 97 | after_first_rename/fresh | installed exact target BINDINGS_CL286_TRUTH_v3.json | PASS |
| 98 | after_first_rename/fresh | installed exact target amendment04_deploy.tar | PASS |
| 99 | after_first_rename/fresh | installed exact target RELEASE_INPUTS.json | PASS |
| 100 | after_first_rename/fresh | journal final installed phase | PASS |
| 101 | after_first_rename/fresh | all moved-in flags committed | PASS |
| 102 | after_first_rename/fresh | stable verifier has reviewed SHA | PASS |
| 103 | after_first_rename/fresh | final installation record exists | PASS |
| 104 | after_first_rename/fresh | pending directory byte-identical | PASS |
| 105 | after_first_rename/fresh | disposable log byte-identical | PASS |
| 106 | after_third_rename | requested interruption was reached | PASS |
| 107 | after_third_rename | durable pre-staging original snapshot retained | PASS |
| 108 | after_third_rename | flushed intent survives interrupted rename | PASS |
| 109 | after_third_rename | journal records every original target | PASS |
| 110 | after_third_rename/interrupted | pending directory byte-identical | PASS |
| 111 | after_third_rename/interrupted | disposable log byte-identical | PASS |
| 112 | after_third_rename | new ID blocked until recovery | PASS |
| 113 | after_third_rename | blocked retry performs no mutation | PASS |
| 114 | after_third_rename | restore succeeds | PASS |
| 115 | after_third_rename | journal original state matches pre-install snapshot | PASS |
| 116 | after_third_rename | restored exact original amendment04 | PASS |
| 117 | after_third_rename | restored exact original amendment04_authority | PASS |
| 118 | after_third_rename | restored exact original CODE_FREEZE_CL286_AMENDMENT_04.md | PASS |
| 119 | after_third_rename | restored exact original BINDINGS_CL286_TRUTH_v3.json | PASS |
| 120 | after_third_rename | restored exact original amendment04_deploy.tar | PASS |
| 121 | after_third_rename | restored exact original RELEASE_INPUTS.json | PASS |
| 122 | after_third_rename | journal restored phase | PASS |
| 123 | after_third_rename/restored | pending directory byte-identical | PASS |
| 124 | after_third_rename/restored | disposable log byte-identical | PASS |
| 125 | after_third_rename | second restore succeeds | PASS |
| 126 | after_third_rename | second restore changes no task/history bytes or member set | PASS |
| 127 | after_third_rename/second_restore | pending directory byte-identical | PASS |
| 128 | after_third_rename/second_restore | disposable log byte-identical | PASS |
| 129 | after_third_rename | fresh installation after restoration succeeds | PASS |
| 130 | after_third_rename/fresh | installed exact target amendment04 | PASS |
| 131 | after_third_rename/fresh | installed exact target amendment04_authority | PASS |
| 132 | after_third_rename/fresh | installed exact target CODE_FREEZE_CL286_AMENDMENT_04.md | PASS |
| 133 | after_third_rename/fresh | installed exact target BINDINGS_CL286_TRUTH_v3.json | PASS |
| 134 | after_third_rename/fresh | installed exact target amendment04_deploy.tar | PASS |
| 135 | after_third_rename/fresh | installed exact target RELEASE_INPUTS.json | PASS |
| 136 | after_third_rename/fresh | journal final installed phase | PASS |
| 137 | after_third_rename/fresh | all moved-in flags committed | PASS |
| 138 | after_third_rename/fresh | stable verifier has reviewed SHA | PASS |
| 139 | after_third_rename/fresh | final installation record exists | PASS |
| 140 | after_third_rename/fresh | pending directory byte-identical | PASS |
| 141 | after_third_rename/fresh | disposable log byte-identical | PASS |
| 142 | during_first_move_in | requested interruption was reached | PASS |
| 143 | during_first_move_in | durable pre-staging original snapshot retained | PASS |
| 144 | during_first_move_in | flushed intent survives interrupted rename | PASS |
| 145 | during_first_move_in | journal records every original target | PASS |
| 146 | during_first_move_in/interrupted | pending directory byte-identical | PASS |
| 147 | during_first_move_in/interrupted | disposable log byte-identical | PASS |
| 148 | during_first_move_in | new ID blocked until recovery | PASS |
| 149 | during_first_move_in | blocked retry performs no mutation | PASS |
| 150 | during_first_move_in | restore succeeds | PASS |
| 151 | during_first_move_in | journal original state matches pre-install snapshot | PASS |
| 152 | during_first_move_in | restored exact original amendment04 | PASS |
| 153 | during_first_move_in | restored exact original amendment04_authority | PASS |
| 154 | during_first_move_in | restored exact original CODE_FREEZE_CL286_AMENDMENT_04.md | PASS |
| 155 | during_first_move_in | restored exact original BINDINGS_CL286_TRUTH_v3.json | PASS |
| 156 | during_first_move_in | restored exact original amendment04_deploy.tar | PASS |
| 157 | during_first_move_in | restored exact original RELEASE_INPUTS.json | PASS |
| 158 | during_first_move_in | journal restored phase | PASS |
| 159 | during_first_move_in/restored | pending directory byte-identical | PASS |
| 160 | during_first_move_in/restored | disposable log byte-identical | PASS |
| 161 | during_first_move_in | second restore succeeds | PASS |
| 162 | during_first_move_in | second restore changes no task/history bytes or member set | PASS |
| 163 | during_first_move_in/second_restore | pending directory byte-identical | PASS |
| 164 | during_first_move_in/second_restore | disposable log byte-identical | PASS |
| 165 | during_first_move_in | fresh installation after restoration succeeds | PASS |
| 166 | during_first_move_in/fresh | installed exact target amendment04 | PASS |
| 167 | during_first_move_in/fresh | installed exact target amendment04_authority | PASS |
| 168 | during_first_move_in/fresh | installed exact target CODE_FREEZE_CL286_AMENDMENT_04.md | PASS |
| 169 | during_first_move_in/fresh | installed exact target BINDINGS_CL286_TRUTH_v3.json | PASS |
| 170 | during_first_move_in/fresh | installed exact target amendment04_deploy.tar | PASS |
| 171 | during_first_move_in/fresh | installed exact target RELEASE_INPUTS.json | PASS |
| 172 | during_first_move_in/fresh | journal final installed phase | PASS |
| 173 | during_first_move_in/fresh | all moved-in flags committed | PASS |
| 174 | during_first_move_in/fresh | stable verifier has reviewed SHA | PASS |
| 175 | during_first_move_in/fresh | final installation record exists | PASS |
| 176 | during_first_move_in/fresh | pending directory byte-identical | PASS |
| 177 | during_first_move_in/fresh | disposable log byte-identical | PASS |
| 178 | during_staging_copy | requested interruption was reached | PASS |
| 179 | during_staging_copy | durable pre-staging original snapshot retained | PASS |
| 180 | during_staging_copy | no production target touched before stage verification | PASS |
| 181 | during_staging_copy | rename journal not published before staging completes | PASS |
| 182 | during_staging_copy/interrupted | pending directory byte-identical | PASS |
| 183 | during_staging_copy/interrupted | disposable log byte-identical | PASS |
| 184 | during_staging_copy | new ID blocked until recovery | PASS |
| 185 | during_staging_copy | blocked retry performs no mutation | PASS |
| 186 | during_staging_copy | restore succeeds | PASS |
| 187 | during_staging_copy | journal original state matches pre-install snapshot | PASS |
| 188 | during_staging_copy | restored exact original amendment04 | PASS |
| 189 | during_staging_copy | restored exact original amendment04_authority | PASS |
| 190 | during_staging_copy | restored exact original CODE_FREEZE_CL286_AMENDMENT_04.md | PASS |
| 191 | during_staging_copy | restored exact original BINDINGS_CL286_TRUTH_v3.json | PASS |
| 192 | during_staging_copy | restored exact original amendment04_deploy.tar | PASS |
| 193 | during_staging_copy | restored exact original RELEASE_INPUTS.json | PASS |
| 194 | during_staging_copy | journal restored phase | PASS |
| 195 | during_staging_copy/restored | pending directory byte-identical | PASS |
| 196 | during_staging_copy/restored | disposable log byte-identical | PASS |
| 197 | during_staging_copy | second restore succeeds | PASS |
| 198 | during_staging_copy | second restore changes no task/history bytes or member set | PASS |
| 199 | during_staging_copy/second_restore | pending directory byte-identical | PASS |
| 200 | during_staging_copy/second_restore | disposable log byte-identical | PASS |
| 201 | during_staging_copy | fresh installation after restoration succeeds | PASS |
| 202 | during_staging_copy/fresh | installed exact target amendment04 | PASS |
| 203 | during_staging_copy/fresh | installed exact target amendment04_authority | PASS |
| 204 | during_staging_copy/fresh | installed exact target CODE_FREEZE_CL286_AMENDMENT_04.md | PASS |
| 205 | during_staging_copy/fresh | installed exact target BINDINGS_CL286_TRUTH_v3.json | PASS |
| 206 | during_staging_copy/fresh | installed exact target amendment04_deploy.tar | PASS |
| 207 | during_staging_copy/fresh | installed exact target RELEASE_INPUTS.json | PASS |
| 208 | during_staging_copy/fresh | journal final installed phase | PASS |
| 209 | during_staging_copy/fresh | all moved-in flags committed | PASS |
| 210 | during_staging_copy/fresh | stable verifier has reviewed SHA | PASS |
| 211 | during_staging_copy/fresh | final installation record exists | PASS |
| 212 | during_staging_copy/fresh | pending directory byte-identical | PASS |
| 213 | during_staging_copy/fresh | disposable log byte-identical | PASS |
| 214 | restore_preserve_gap | interrupted mixed installation prepared | PASS |
| 215 | restore_preserve_gap | restore itself interrupted at restore_preserve_gap | PASS |
| 216 | restore_preserve_gap/interrupted_restore | pending directory byte-identical | PASS |
| 217 | restore_preserve_gap/interrupted_restore | disposable log byte-identical | PASS |
| 218 | restore_preserve_gap | restore succeeds | PASS |
| 219 | restore_preserve_gap | journal original state matches pre-install snapshot | PASS |
| 220 | restore_preserve_gap | restored exact original amendment04 | PASS |
| 221 | restore_preserve_gap | restored exact original amendment04_authority | PASS |
| 222 | restore_preserve_gap | restored exact original CODE_FREEZE_CL286_AMENDMENT_04.md | PASS |
| 223 | restore_preserve_gap | restored exact original BINDINGS_CL286_TRUTH_v3.json | PASS |
| 224 | restore_preserve_gap | restored exact original amendment04_deploy.tar | PASS |
| 225 | restore_preserve_gap | restored exact original RELEASE_INPUTS.json | PASS |
| 226 | restore_preserve_gap | journal restored phase | PASS |
| 227 | restore_preserve_gap/restored | pending directory byte-identical | PASS |
| 228 | restore_preserve_gap/restored | disposable log byte-identical | PASS |
| 229 | restore_preserve_gap | second restore succeeds | PASS |
| 230 | restore_preserve_gap | second restore changes no task/history bytes or member set | PASS |
| 231 | restore_preserve_gap/second_restore | pending directory byte-identical | PASS |
| 232 | restore_preserve_gap/second_restore | disposable log byte-identical | PASS |
| 233 | restore_original_gap | interrupted mixed installation prepared | PASS |
| 234 | restore_original_gap | restore itself interrupted at restore_original_gap | PASS |
| 235 | restore_original_gap/interrupted_restore | pending directory byte-identical | PASS |
| 236 | restore_original_gap/interrupted_restore | disposable log byte-identical | PASS |
| 237 | restore_original_gap | restore succeeds | PASS |
| 238 | restore_original_gap | journal original state matches pre-install snapshot | PASS |
| 239 | restore_original_gap | restored exact original amendment04 | PASS |
| 240 | restore_original_gap | restored exact original amendment04_authority | PASS |
| 241 | restore_original_gap | restored exact original CODE_FREEZE_CL286_AMENDMENT_04.md | PASS |
| 242 | restore_original_gap | restored exact original BINDINGS_CL286_TRUTH_v3.json | PASS |
| 243 | restore_original_gap | restored exact original amendment04_deploy.tar | PASS |
| 244 | restore_original_gap | restored exact original RELEASE_INPUTS.json | PASS |
| 245 | restore_original_gap | journal restored phase | PASS |
| 246 | restore_original_gap/restored | pending directory byte-identical | PASS |
| 247 | restore_original_gap/restored | disposable log byte-identical | PASS |
| 248 | restore_original_gap | second restore succeeds | PASS |
| 249 | restore_original_gap | second restore changes no task/history bytes or member set | PASS |
| 250 | restore_original_gap/second_restore | pending directory byte-identical | PASS |
| 251 | restore_original_gap/second_restore | disposable log byte-identical | PASS |

### 阻塞异常原文

```text
Traceback (most recent call last):
  File "D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\tests\revision04_install.py", line 337, in main
    run_cases()
  File "D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\tests\revision04_install.py", line 312, in run_cases
    negative(text, helper, commands, kind)
  File "D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\tests\revision04_install.py", line 232, in negative
    target.symlink_to(task / 'access_log_pending/absent_target.json')
  File "C:\Users\12254\AppData\Local\Programs\Python\Python39\lib\pathlib.py", line 1403, in symlink_to
    self._accessor.symlink(target, self, target_is_directory)
OSError: [WinError 1314] 客户端没有所需的特权。: 'D:\\Codex\\2026-10-23\\task-5\\cl286_noise_controls_execution\\amendment04_work\\revision04_fixture\\dangling_pending_link\\s\\t\\access_log_pending\\absent_target.json' -> 'D:\\Codex\\2026-10-23\\task-5\\cl286_noise_controls_execution\\amendment04_work\\revision04_fixture\\dangling_pending_link\\s\\t\\CODE_FREEZE_CL286_AMENDMENT_04.md'
```

## 4. 正式状态与边界核对

真实 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\access_log_pending\` 开始和结束均存在且为空。没有在其中创建测试文件。

正式日志只通过 Get-FileHash 计算 SHA-256，没有读取供内容分析、修改或追加：

- 开始：`f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3`。
- 结束：`f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3`。

未打开真值、H5、逐窗结果或评估标签；没有服务器连接；未删除 fixture 外的任何内容。未使用 skill、子代理或多代理。继承的修订 02 4,825 条断言没有重跑；本次也不把它们记为新通过条数。

## 5. 证据索引

| 文件 | SHA-256 |
|---|---|
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision04_checks\INPUT_HASHES_BEFORE.json` | `f3076064058e878d82cde71f6046fd46d9c090db0f83389dc8b923412f7b5e51` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision04_checks\INPUT_HASHES_AFTER.json` | `1ce3c890ee0f16e3301294dad0b6281e550aee82a65298ffe099e459ffc5f9ea` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision04_checks\AMENDMENT04_BEFORE.json` | `39b01b3eebb12001e571d10c558831407dbfb52c41bc93f33a39c33f1b3c1a0a` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision04_checks\SCOPE_PROOF.json` | `349c6049d5195933e50ec4da8d9b189a2fd241df8157f52e1b314f683fecafda` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision04_checks\FORMAL_LOG_BEFORE.json` | `f1c38092e082966913b7950d1c018b010bc38cef340fefccd0eca240964504d4` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision04_checks\FORMAL_LOG_AFTER.json` | `f1c38092e082966913b7950d1c018b010bc38cef340fefccd0eca240964504d4` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision04_checks\RELEASE_PROCEDURE_BEFORE.md` | `aaa43da937cb4cefaad0a7f60946d3dab4e65b83a2490a845fa70530ee5561d6` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision04_checks\RUNTIME_SECTION.md` | `4ec0095211ffc88806d9f1cc913c210692a66459465d48044f97933994d64e51` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision04_checks\RELEASE_PROCEDURE.diff` | `e96a59a1840eee54f0e4cbd98998893d383574739a08a7f4a1eb9b5edfa60e17` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision04_checks\program_common.py` | `ebdd103d1bf8ae710e8cfcfcd0c7a8db2e6ef0594fbac3571da5ae66bcc32f76` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision04_checks\install_body.py` | `b1b4dbf73dffeedaaf6267d2b75e4ff62b6b4d8e5572eff04ef8abc44ece6538` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision04_checks\restore_body.py` | `700d963098b63ed1a74daa1cc7de6c821c28a69eb79c45e777accd518d9d4f1b` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\tests\revision04_install.py` | `e1d05b2d7578384e395f2033590499ba00df0686a7295e92306402fe00cbba57` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\tests\revision03_runtime_root.py` | `53de021ff0deb7970fe5a23669c77c74d18f2b8bb70932fd41e0acb7eb154c7f` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\revision04_fixture\results.json` | `f7267ddc6b304d3809b710ba4f9c3407de862c0a1b49d7f38b469719e928bb22` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\revision04_fixture\previous_attempts\attempt_01\results.json` | `982b1cc081408f1538b4430371061c6c7766e33366991f98ed5e195fe5122bd3` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\revision04_fixture\previous_attempts\attempt_02\results.json` | `03b20c2335a068190c9907c3f23d7acb51245766fca2292cba9c54c72a1f6c5d` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision04_checks\STOP_RECORD.json` | `62ee0783b1737b8df537905088da5f54bcfd2f140324910709171f82dffc3df8` |
