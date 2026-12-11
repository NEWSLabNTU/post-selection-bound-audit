# CL286 amendment 04 revision 03 回报

完成时间：2026-11-20T16:20:03+08:00（Asia/Taipei）。第 19 条运行合同已写入；唯一新增测试的 83 条断言全过；清单内 4,394 个文件和 4,377 个子目录已删除，access_log_pending 根目录保留且为空。正式日志只计算 SHA-256，前后相同。

本次未使用 skill、子代理或多代理；未连接服务器，未打开真值、H5、逐窗结果或评估标签；未运行任何已有测试、构建器或核对器；未正式构建、冻结、发行、安装或部署。修订 02 的 4,825 条断言继续作为未改代码的既有证据，本次没有重跑。

## 1. 输入核对与范围

派发与三份指定文档的 SHA 均相符。

| 文档（相对 task-5） | SHA-256 | 核对 |
|---|---|---|
| `cl411_gate_heldout_confirmation_cl286_resolution02/PROMPT_CL286_AMENDMENT_04_REVISION_03.md` | `27c3e577d75b1e22d4cb38889b4a6ebc70df31fed60128c77172da76002f7da3` | PASS |
| `cl409_gate_three_deliveries_1524/RESOLUTION_CL286_AMENDMENT_04_REVISION_02.md` | `dc8c38f5705a74d5e3169e4ed29dfaa35110fc6eb3dfbdb5a4e87886c68a13a4` | PASS |
| `cl402_gate_womd_v0_13/RULINGS_2026-11-20_1242_two_items.md` | `27e1336ae54efd9d03b2960dc828640a4238e4af95837f875fc69b1b664b045a` | PASS |
| `cl410_rulings_1539_freeze_exposure/RULINGS_2026-11-20_1539_three_items.md` | `c83048caee6b6b5ad43ce32f37d0483b7781475cef4e6448e358617d300a475e` | PASS |

八份指定运行/发行输入的前后值：

| 文件（相对 CL286 任务根） | 修改前 SHA-256 | 修改后 SHA-256 | 结果 |
|---|---|---|---|
| `RELEASE_PROCEDURE_AMENDMENT_04.md` | `a027155a74e6594ee4ce9eb2c1bf153d8e8a6940add5258fcd4e612cec0c48c4` | `aaa43da937cb4cefaad0a7f60946d3dab4e65b83a2490a845fa70530ee5561d6` | SECTION INSERTED |
| `amendment04/cl286_controller.py` | `bc8f67c7b35e9692c31fa5559857e3792af1698d6aa4173f587f7ba6b1af6e1c` | `bc8f67c7b35e9692c31fa5559857e3792af1698d6aa4173f587f7ba6b1af6e1c` | UNCHANGED |
| `amendment04/cl286_truth.py` | `a79f3f532ee6fcb08b034c9e26b3927fae98560cea3e1d212eb7955d8f8d9b7b` | `a79f3f532ee6fcb08b034c9e26b3927fae98560cea3e1d212eb7955d8f8d9b7b` | UNCHANGED |
| `amendment04/cl286_preflight.py` | `52aad52afdcba5593a687225244bb51580f812218c91083e27ed38ea7375ecae` | `52aad52afdcba5593a687225244bb51580f812218c91083e27ed38ea7375ecae` | UNCHANGED |
| `amendment04/cl286_runtime.py` | `d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f` | `d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f` | UNCHANGED |
| `amendment04/config.json` | `09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03` | `09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03` | UNCHANGED |
| `amendment04/tests/release_revision01.py` | `133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4` | `133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4` | UNCHANGED |
| `amendment04/tests/verify_release_revision01.py` | `a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4` | `a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4` | UNCHANGED |

amendment04 下原有 65 个文件逐个摘要相等，唯一新增文件为 tests/revision03_runtime_root.py。四个生产 .py、config、builder、verifier 的字节均未改。

## 2. 发布程序新增节全文与差异

程序路径：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04.md`。
新 SHA-256：`aaa43da937cb4cefaad0a7f60946d3dab4e65b83a2490a845fa70530ee5561d6`。

只在原“后续部署核对”节前插入下列“运行位置与安装”节；删除这一插入块及其分隔空行后，与原文件的每一个字节相同，没有改动其他行。完整 unified diff：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision03_checks\RELEASE_PROCEDURE.diff`，SHA-256 `de0714d175fd6f72536f42e6b40c902a80128fab024cbb18897fc6086796f256`。原程序字节保存在 RELEASE_PROCEDURE_BEFORE.md；新增节原文保存在 RUNTIME_SECTION.md。

---

## 运行位置与安装

以下是后续获准发行后的运行合同，本次修订 03 不执行正式构建、冻结、安装或部署。

**唯一桌面运行位置。** 控制器固定为 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py`，其解析后的任务根固定为 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution`。预检、真值阶段、`--attach`、`--continue` 以及每次桌面重启后的接续均使用这个绝对路径。代码的 `Path(__file__).resolve().parent.parent` 得到该任务根，`task.parent / 'cl149_seed2_usability_gate' / 'DEV_TRUTH_ACCESS_LOG.md'` 因而恰好指向正式日志 `D:\Codex\2026-10-23\task-5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`；与当前工作目录或控制器会话时间戳无关。不得迁移任务根、日志或其解析目标，不得通过另一副本或新建链接替代这个位置。

**安装顺序。** 先完成上文独立审批、发行核对和全成员提取核对，再执行下列安装命令。操作员确认没有本地控制器正在使用待替换的包；不停止或重启远端运行。对已有运行只准重装其原来同一份冻结、同一份绑定的发行；改变冻结或绑定不能用于接续旧运行，须另行派发。`INSTALL_ID_FROM_DISPATCH` 必须是新目录名，四个 `*_SHA_FROM_DISPATCH` 是后续派发独立给出的 SHA-256，未给齐不得安装。

安装把核对树中的 `amendment04/`（包括生成的 manifest）及 `amendment04_authority/` 放回任务根；把发行目录的冻结记录、v3 绑定、tar 和 RELEASE_INPUTS 放在任务根。桌面绑定副本是待核对、待后续部署的同一份字节，`--remote-bindings` 指向服务器将来安装的相同 v3 文件；本机复制不等于远端部署。每个放置文件均与已核对的源文件及钉住的摘要比对。旧包（包括 tests）、旧依据和被替换的四个根目录文件原样移入本任务 `installation_history/<安装 ID>/`，逐文件验证保留。旧发行目录、核对树、v1/v2 绑定、历史冻结、truth/preflight/controller 会话、报告与日志保持原位。`access_log_pending/` 不属于安装清单：不创建、不替换、不移动、不删除其中任何目录或文件；安装程序也不读正式日志。

以下 PowerShell 命令中的 Python 程序是安装的完整操作，不需要另写安装器。只操作白名单目标，移动前校验解析后的绝对路径仍在任务根内；拒绝包内或路径祖先的重解析点。安装任何一步失败，停止并保留安装历史，不运行控制器。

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
import hashlib, json, os, re, shutil, sys
from pathlib import Path

task, release, tree = [Path(v).resolve(strict=True) for v in sys.argv[1:4]]
tag, inputs_sha, manifest_sha, freeze_sha, bindings_sha = sys.argv[4:9]
assert re.fullmatch(r'[A-Za-z0-9_-]+', tag), 'invalid installation ID'
assert all(re.fullmatch(r'[0-9a-f]{64}', v) for v in (inputs_sha, manifest_sha, freeze_sha, bindings_sha)), 'dispatch SHA required'
assert release.is_relative_to(task) and tree.is_relative_to(task)
assert release != tree and release != task and tree != task
def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def within(path):
    path = Path(path)
    assert path.resolve().is_relative_to(task) and path.resolve() != task, str(path)
    current = path
    while current != task:
        if current.exists():
            assert not (current.lstat().st_file_attributes & 1024), 'reparse point: ' + str(current)
        current = current.parent
    return path
def files(directory):
    result = {}
    for path in directory.rglob('*'):
        within(path)
        if path.is_file():
            result[path.relative_to(directory).as_posix()] = sha(path)
    return result
for directory in (release, tree):
    within(directory)
inputs_path = release / 'RELEASE_INPUTS.json'
assert sha(inputs_path) == inputs_sha
inputs = json.loads(inputs_path.read_bytes())
members = inputs['members']
assert members and members.get('amendment04/manifest.json') == manifest_sha
assert inputs['freeze_identity']['manifest_sha256'] == manifest_sha
observed = {}
for name in ('amendment04', 'amendment04_authority'):
    for relative, digest in files(tree / name).items():
        observed[name + '/' + relative] = digest
assert observed == members, 'verified member set/bytes differ'
assert sha(release / 'manifest.json') == manifest_sha
root_files = {
    'CODE_FREEZE_CL286_AMENDMENT_04.md': freeze_sha,
    'BINDINGS_CL286_TRUTH_v3.json': bindings_sha,
    'amendment04_deploy.tar': inputs['freeze_identity']['package_sha256'],
    'RELEASE_INPUTS.json': inputs_sha,
}
for name, digest in root_files.items():
    assert sha(within(release / name)) == digest, name
history = within(task / 'installation_history' / tag)
assert not history.exists(), 'installation history already exists'
names = ['amendment04', 'amendment04_authority'] + list(root_files)
assert 'access_log_pending' not in names
before = {}
for name in names:
    target = within(task / name)
    within(history / name)
    if target.exists():
        before[name] = files(target) if target.is_dir() else sha(target)
history.mkdir(parents=True)
for name in names:
    target = within(task / name)
    saved = within(history / name)
    if target.exists():
        target.rename(saved)
        actual = files(saved) if saved.is_dir() else sha(saved)
        assert actual == before[name], 'old bytes not preserved: ' + name
for name in ('amendment04', 'amendment04_authority'):
    shutil.copytree(tree / name, within(task / name))
for name in root_files:
    shutil.copyfile(release / name, within(task / name))
placed = {name: sha(within(task / name)) for name in members}
assert placed == members, 'installed package differs from verified tree'
for name, digest in root_files.items():
    assert sha(task / name) == digest == sha(release / name), name
record = dict(task_root=str(task), verified_members=placed,
              root_files=root_files, preserved_before=before,
              pending_directory_touched=False)
(history / 'INSTALLED_FILES.json').write_bytes((json.dumps(record, sort_keys=True, indent=2) + '\n').encode())
print(json.dumps(dict(installed=True, record=str(history / 'INSTALLED_FILES.json'))))
# CL286_INSTALL_SEQUENCE_END
'@ | & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B - $TaskRoot $ReviewedRelease $VerifiedTree $InstallId $ReleaseInputsSha $ManifestSha $FreezeSha $BindingsV3Sha
if ($LASTEXITCODE -ne 0) { throw 'Installation failed; do not run controller' }
```

安装后运行的包就是任务根下的 `amendment04/`，不是发行输出或核对副本。旧 tests 被保存在安装历史中，不进入新运行包。上文 verifier 的 `--tree` 完整成员检查对应无额外文件的核对树；安装脚本再逐一对照同一成员表和四个根文件，并记录 `INSTALLED_FILES.json`，不是把核对成功当成安装完成。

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

完整差异如下：

```diff
--- before/RELEASE_PROCEDURE_AMENDMENT_04.md
+++ after/RELEASE_PROCEDURE_AMENDMENT_04.md
@@ -45,6 +45,136 @@
 5. v3 与 v2 逐字段比较：只改顶层 `freeze_sha256`；在 `files` 新加 `authority_amendment04_dispatch` 与 `authority_amendment04_transport` 两条，其 path/SHA 必须等于配置最后两份 T8 依据。其余值（包括 CL168 许可、种子、数据路径、历史摘要、容量与训练规则）全部相等。构建器不读取任何真值、结果或远端输入。
 6. 输出是 `manifest.json`、`amendment04_deploy.tar`、`CODE_FREEZE_CL286_AMENDMENT_04.md`、`BINDINGS_CL286_TRUTH_v3.json`、`RELEASE_INPUTS.json`；执行方把全部摘要、确切命令、环境、身份及逐成员核对结果写入后续发行回报。冻结 JSON 身份块的 signed_at 必须由构建器在实际生成冻结记录时取当前带时区时间；source_approved_at 单独保留审批记录 signed_at。批准人、构建者、核对者、审批引用及四份 SHA（审批、源码快照、构建器、核对器）必须与独立钉住的审批逐项一致。核对器拒绝未来或早于源码批准的冻结时间。生产 freeze_time 与回执格式保持原样。
 
+## 运行位置与安装
+
+以下是后续获准发行后的运行合同，本次修订 03 不执行正式构建、冻结、安装或部署。
+
+**唯一桌面运行位置。** 控制器固定为 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py`，其解析后的任务根固定为 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution`。预检、真值阶段、`--attach`、`--continue` 以及每次桌面重启后的接续均使用这个绝对路径。代码的 `Path(__file__).resolve().parent.parent` 得到该任务根，`task.parent / 'cl149_seed2_usability_gate' / 'DEV_TRUTH_ACCESS_LOG.md'` 因而恰好指向正式日志 `D:\Codex\2026-10-23\task-5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`；与当前工作目录或控制器会话时间戳无关。不得迁移任务根、日志或其解析目标，不得通过另一副本或新建链接替代这个位置。
+
+**安装顺序。** 先完成上文独立审批、发行核对和全成员提取核对，再执行下列安装命令。操作员确认没有本地控制器正在使用待替换的包；不停止或重启远端运行。对已有运行只准重装其原来同一份冻结、同一份绑定的发行；改变冻结或绑定不能用于接续旧运行，须另行派发。`INSTALL_ID_FROM_DISPATCH` 必须是新目录名，四个 `*_SHA_FROM_DISPATCH` 是后续派发独立给出的 SHA-256，未给齐不得安装。
+
+安装把核对树中的 `amendment04/`（包括生成的 manifest）及 `amendment04_authority/` 放回任务根；把发行目录的冻结记录、v3 绑定、tar 和 RELEASE_INPUTS 放在任务根。桌面绑定副本是待核对、待后续部署的同一份字节，`--remote-bindings` 指向服务器将来安装的相同 v3 文件；本机复制不等于远端部署。每个放置文件均与已核对的源文件及钉住的摘要比对。旧包（包括 tests）、旧依据和被替换的四个根目录文件原样移入本任务 `installation_history/<安装 ID>/`，逐文件验证保留。旧发行目录、核对树、v1/v2 绑定、历史冻结、truth/preflight/controller 会话、报告与日志保持原位。`access_log_pending/` 不属于安装清单：不创建、不替换、不移动、不删除其中任何目录或文件；安装程序也不读正式日志。
+
+以下 PowerShell 命令中的 Python 程序是安装的完整操作，不需要另写安装器。只操作白名单目标，移动前校验解析后的绝对路径仍在任务根内；拒绝包内或路径祖先的重解析点。安装任何一步失败，停止并保留安装历史，不运行控制器。
+
+```powershell
+$TaskRoot = 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
+$ReviewedRelease = Join-Path $TaskRoot 'amendment04_release_reviewed_01'
+$VerifiedTree = Join-Path $TaskRoot 'amendment04_release_verify_01'
+$InstallId = 'INSTALL_ID_FROM_DISPATCH'
+$ReleaseInputsSha = 'RELEASE_INPUTS_SHA_FROM_DISPATCH'
+$ManifestSha = 'MANIFEST_SHA_FROM_DISPATCH'
+$FreezeSha = 'FREEZE_SHA_FROM_DISPATCH'
+$BindingsV3Sha = 'BINDINGS_V3_SHA_FROM_DISPATCH'
+@'
+# CL286_INSTALL_SEQUENCE_BEGIN
+import hashlib, json, os, re, shutil, sys
+from pathlib import Path
+
+task, release, tree = [Path(v).resolve(strict=True) for v in sys.argv[1:4]]
+tag, inputs_sha, manifest_sha, freeze_sha, bindings_sha = sys.argv[4:9]
+assert re.fullmatch(r'[A-Za-z0-9_-]+', tag), 'invalid installation ID'
+assert all(re.fullmatch(r'[0-9a-f]{64}', v) for v in (inputs_sha, manifest_sha, freeze_sha, bindings_sha)), 'dispatch SHA required'
+assert release.is_relative_to(task) and tree.is_relative_to(task)
+assert release != tree and release != task and tree != task
+def sha(path):
+    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
+def within(path):
+    path = Path(path)
+    assert path.resolve().is_relative_to(task) and path.resolve() != task, str(path)
+    current = path
+    while current != task:
+        if current.exists():
+            assert not (current.lstat().st_file_attributes & 1024), 'reparse point: ' + str(current)
+        current = current.parent
+    return path
+def files(directory):
+    result = {}
+    for path in directory.rglob('*'):
+        within(path)
+        if path.is_file():
+            result[path.relative_to(directory).as_posix()] = sha(path)
+    return result
+for directory in (release, tree):
+    within(directory)
+inputs_path = release / 'RELEASE_INPUTS.json'
+assert sha(inputs_path) == inputs_sha
+inputs = json.loads(inputs_path.read_bytes())
+members = inputs['members']
+assert members and members.get('amendment04/manifest.json') == manifest_sha
+assert inputs['freeze_identity']['manifest_sha256'] == manifest_sha
+observed = {}
+for name in ('amendment04', 'amendment04_authority'):
+    for relative, digest in files(tree / name).items():
+        observed[name + '/' + relative] = digest
+assert observed == members, 'verified member set/bytes differ'
+assert sha(release / 'manifest.json') == manifest_sha
+root_files = {
+    'CODE_FREEZE_CL286_AMENDMENT_04.md': freeze_sha,
+    'BINDINGS_CL286_TRUTH_v3.json': bindings_sha,
+    'amendment04_deploy.tar': inputs['freeze_identity']['package_sha256'],
+    'RELEASE_INPUTS.json': inputs_sha,
+}
+for name, digest in root_files.items():
+    assert sha(within(release / name)) == digest, name
+history = within(task / 'installation_history' / tag)
+assert not history.exists(), 'installation history already exists'
+names = ['amendment04', 'amendment04_authority'] + list(root_files)
+assert 'access_log_pending' not in names
+before = {}
+for name in names:
+    target = within(task / name)
+    within(history / name)
+    if target.exists():
+        before[name] = files(target) if target.is_dir() else sha(target)
+history.mkdir(parents=True)
+for name in names:
+    target = within(task / name)
+    saved = within(history / name)
+    if target.exists():
+        target.rename(saved)
+        actual = files(saved) if saved.is_dir() else sha(saved)
+        assert actual == before[name], 'old bytes not preserved: ' + name
+for name in ('amendment04', 'amendment04_authority'):
+    shutil.copytree(tree / name, within(task / name))
+for name in root_files:
+    shutil.copyfile(release / name, within(task / name))
+placed = {name: sha(within(task / name)) for name in members}
+assert placed == members, 'installed package differs from verified tree'
+for name, digest in root_files.items():
+    assert sha(task / name) == digest == sha(release / name), name
+record = dict(task_root=str(task), verified_members=placed,
+              root_files=root_files, preserved_before=before,
+              pending_directory_touched=False)
+(history / 'INSTALLED_FILES.json').write_bytes((json.dumps(record, sort_keys=True, indent=2) + '\n').encode())
+print(json.dumps(dict(installed=True, record=str(history / 'INSTALLED_FILES.json'))))
+# CL286_INSTALL_SEQUENCE_END
+'@ | & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B - $TaskRoot $ReviewedRelease $VerifiedTree $InstallId $ReleaseInputsSha $ManifestSha $FreezeSha $BindingsV3Sha
+if ($LASTEXITCODE -ne 0) { throw 'Installation failed; do not run controller' }
+```
+
+安装后运行的包就是任务根下的 `amendment04/`，不是发行输出或核对副本。旧 tests 被保存在安装历史中，不进入新运行包。上文 verifier 的 `--tree` 完整成员检查对应无额外文件的核对树；安装脚本再逐一对照同一成员表和四个根文件，并记录 `INSTALLED_FILES.json`，不是把核对成功当成安装完成。
+
+**四种模式的精确命令。** 后续派发给出 `FREEZE_SHA_FROM_DISPATCH`、`BINDINGS_V3_SHA_FROM_DISPATCH` 和接续用的 `RUN_ID_FROM_DISPATCH`。下列路径与已核对 config 的 desktop.python、launch.work 一致；真值运行 ID 为 `truth_run_01`，预检接续使用原预检 ID，`--attach`/`--continue` 会按 ID 自动区分。每次重启后仍使用同一控制器绝对路径和原身份；不得把接续改成一个新的默认启动。
+
+```powershell
+# CL286_MODE_PREFLIGHT
+& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py' --freeze-sha FREEZE_SHA_FROM_DISPATCH --bindings-sha BINDINGS_V3_SHA_FROM_DISPATCH --remote-bindings '/home/thsxw/cl131/cl286_noise_controls_execution/BINDINGS_CL286_TRUTH_v3.json' --preflight
+# CL286_MODE_TRUTH
+& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py' --freeze-sha FREEZE_SHA_FROM_DISPATCH --bindings-sha BINDINGS_V3_SHA_FROM_DISPATCH --remote-bindings '/home/thsxw/cl131/cl286_noise_controls_execution/BINDINGS_CL286_TRUTH_v3.json'
+# CL286_MODE_ATTACH
+& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py' --freeze-sha FREEZE_SHA_FROM_DISPATCH --bindings-sha BINDINGS_V3_SHA_FROM_DISPATCH --remote-bindings '/home/thsxw/cl131/cl286_noise_controls_execution/BINDINGS_CL286_TRUTH_v3.json' --attach RUN_ID_FROM_DISPATCH
+# CL286_MODE_CONTINUE
+& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py' --freeze-sha FREEZE_SHA_FROM_DISPATCH --bindings-sha BINDINGS_V3_SHA_FROM_DISPATCH --remote-bindings '/home/thsxw/cl131/cl286_noise_controls_execution/BINDINGS_CL286_TRUTH_v3.json' --continue RUN_ID_FROM_DISPATCH
+```
+
+**禁止其他运行副本。** 发行输出目录、验证提取目录、tests、安装历史及任何其他位置的控制器，一律不得对正式日志运行。代码并没有硬编码本生产目录的普遍拒绝开关；错根副本可能读错日志，也可能对同一日志使用另一待补目录，不能依赖其偶然报错来代替这个禁止条款。操作员在运行前核对解析后的控制器路径、任务根、冻结/绑定身份和下项键值，不符即停止。
+
+**运行核对清单。** 不导入控制器，按其第 88–89 行表达式计算：`hashlib.sha256(os.path.normcase(str(Path(r'D:\Codex\2026-10-23\task-5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md').resolve())).encode('utf-8')).hexdigest()[:16]`。本机重算结果为 `bab5f9d644f49b8a`；规范路径为 `d:\codex\2026-10-23\task-5\cl149_seed2_usability_gate\dev_truth_access_log.md`。每次安装、重启与接续记录该键，以及持久待补目录 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\access_log_pending\bab5f9d644f49b8a`。安装不清空它；存在正式待补事务时保留原字节，让同根真值阶段的对账恢复，预检只读并按现有规则停下。
+
+**停止后的操作员回报。** 按 2026-11-20 12:42 裁定，每条“不确定访问”消耗 15 次授权预算中的一个名额。物理打开次数仍为未知，不能为了记预算把 opens 改为 1，也不能把 null 当成 0；该名额不回收，该角色不替换、不补开、不重开。N 为此前消耗预算的访问加上每条不确定访问的一次，停止回报由操作员明确列出相关角色，并使用汇总行 `budget used: N of 15; physical opens: unknown for <roles>`。例如仅 A1 不确定时写 `budget used: 1 of 15; physical opens: unknown for A1`。此为人工回报约定，不改变生产代码、计数器或 15 次预算。
+
+
 ## 后续部署核对
 
 用户已告知训练结束；后续派发如获准部署，第一条远端命令仍是 `nvidia-smi`。本次没有执行。届时先上传到新的本任务自建校验目录；先核对 tar 与审批 SHA，再用同一独立核对器的 `--tree` 对本机及远端安装树逐成员核对，不能直接覆盖旧包。远端执行标准形式：
```

## 3. 唯一新增测试

测试文件：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\tests\revision03_runtime_root.py`。
SHA-256：`d9c5efe6603f1ee08e4aea2850396848fd30517f8b295c8e8d3921d572f268d9`。

仅执行一次该测试主入口：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\tests\revision03_runtime_root.py'
```

结果：83 / 83 通过，exceptions=[]。完整实际值、期望值和字节比较摘要位于 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\revision03_fixture\results.json`，SHA-256 `803347c20055ff5c422282adafc9bc040c9b2cfe20325a0f7cca662e0649a4fa`。本机为 Windows 原生 Python 3.9.13，使用真实原生日志写锁。

测试从发布程序提取安装程序原文和四种模式的命令参数；在本任务 `amendment04_work/revision03_fixture/` 新建的唯一隔离树内，以合成路径与摘要代入。先由原 append_receipt 在真实写锁内发布待补事务，再在原始日志写入中间 fsync 并终止该测试子进程；随后原样执行文档中的安装程序。正式源码只复制进隔离树，配置中的执行器和连接输入仅在该树内替换，未改正式配置。

attach、continue 分别使用独立合成日志，经 runpy 执行安装后原控制器 __main__，sys.argv 精确来自文档命令的参数化版本。main、参数解析、pending_directory、inspect_journal、recover_pending_append、append_receipt 和 acknowledgement 处理均为原函数；仅外部 subprocess 响应由纯元数据替身提供，所有实际外部子进程调用和新 Access.acquire 均被禁止并计数。没有运行真值阶段或已有测试。新测试创建的 manifest、未签名身份块、绑定和非 tar 占位文件只是安装接口的合成元数据；没有运行 builder/verifier，也不构成正式构建或冻结。

两条接续路径都保留同一 pending 目录和记录原字节，精确补齐原后缀，保留第 5 条及原时间 `2026-01-02T03:04:05+08:00`，A1 只出现一条权威回执，新增角色打开为 0。模拟对象是已停止的不确定 A1，所以 attach 保留退出码 1，continue 在日志确认后收到外部元数据替身的“不重开”拒绝；这里不声称通过了真实远端资格检查。

### 错根副本的实际行为

错根副本具有完整有效的合成 manifest/冻结，位于同一 site 下的另一任务根，因此实际推导到同一个合成日志，却找不到原根的 pending 事务。它在解析未修补的 UTF-8 残尾时失败；失败前没有追加、没有连接请求、没有新角色打开，原日志残尾逐字节保留。

| 命令 | 异常类型 | 原始错误 | 外部请求数 | 新角色打开数 |
|---|---|---|---:|---:|
| --attach | UnicodeDecodeError | 'utf-8' codec can't decode byte 0xe7 in position 47: unexpected end of data | 0 | 0 |
| --continue | UnicodeDecodeError | 'utf-8' codec can't decode byte 0xe7 in position 47: unexpected end of data | 0 | 0 |

这不是代码对所有错根副本的一般自动拒绝保证。其他残尾形态可能不同；生产安全条件是文档明确的唯一固定控制器路径及禁止其他副本条款，不依赖偶然异常。

### 每条断言与结果

下表 PASS 表示实际值与期望值相等；完整两值均在上述 results.json 中。

| # | 用例 | 断言 | 结果 |
|---:|---|---|---|
| 1 | documented modes | preflight fixed absolute controller | PASS |
| 2 | documented modes | preflight fixed native interpreter | PASS |
| 3 | documented modes | truth fixed absolute controller | PASS |
| 4 | documented modes | truth fixed native interpreter | PASS |
| 5 | documented modes | attach fixed absolute controller | PASS |
| 6 | documented modes | attach fixed native interpreter | PASS |
| 7 | documented modes | continue fixed absolute controller | PASS |
| 8 | documented modes | continue fixed native interpreter | PASS |
| 9 | attach | canonical pending location uses the disposable installed task | PASS |
| 10 | attach | real native append process dies after pending publication | PASS |
| 11 | attach | pending entry digest matches original bytes | PASS |
| 12 | attach | log actually torn inside UTF8 after durable pending | PASS |
| 13 | attach | exact documented installation body succeeds | PASS |
| 14 | attach | installed production controller bytes remain exact | PASS |
| 15 | attach | manifest.json installed from reviewed release | PASS |
| 16 | attach | CODE_FREEZE_CL286_AMENDMENT_04.md installed bytes verified | PASS |
| 17 | attach | BINDINGS_CL286_TRUTH_v3.json installed bytes verified | PASS |
| 18 | attach | amendment04_deploy.tar installed bytes verified | PASS |
| 19 | attach | RELEASE_INPUTS.json installed bytes verified | PASS |
| 20 | attach | old package including tests preserved | PASS |
| 21 | attach | pre-existing desktop run evidence preserved | PASS |
| 22 | attach | pre-existing report preserved | PASS |
| 23 | attach | pending directory unchanged across package installation | PASS |
| 24 | attach | all pending bytes unchanged by installation | PASS |
| 25 | attach | installation did not repair or modify torn log | PASS |
| 26 | attach | different root derives the same physical disposable log | PASS |
| 27 | attach | alternate controller harness completes observation | PASS |
| 28 | attach | different root fails before append on torn UTF8 | PASS |
| 29 | attach | different root leaves exact torn bytes unchanged | PASS |
| 30 | attach | different root makes no transport request | PASS |
| 31 | attach | different root creates no pending directory | PASS |
| 32 | attach | different root opens no additional role | PASS |
| 33 | attach | documented reconnect harness completes | PASS |
| 34 | attach | actual installed main received documented argv | PASS |
| 35 | attach | reconnect retains stopped-run outcome | PASS |
| 36 | attach | exact missing suffix repaired | PASS |
| 37 | attach | already written torn prefix retained | PASS |
| 38 | attach | original entry number retained | PASS |
| 39 | attach | original acknowledged number retained | PASS |
| 40 | attach | original acknowledged time retained | PASS |
| 41 | attach | exactly one authoritative A1 entry | PASS |
| 42 | attach | pending transaction still exact after reconnect | PASS |
| 43 | attach | reconnect opens no additional role | PASS |
| 44 | attach | reconnect makes no actual external subprocess | PASS |
| 45 | attach | attach never requests a launch | PASS |
| 46 | continue | canonical pending location uses the disposable installed task | PASS |
| 47 | continue | real native append process dies after pending publication | PASS |
| 48 | continue | pending entry digest matches original bytes | PASS |
| 49 | continue | log actually torn inside UTF8 after durable pending | PASS |
| 50 | continue | exact documented installation body succeeds | PASS |
| 51 | continue | installed production controller bytes remain exact | PASS |
| 52 | continue | manifest.json installed from reviewed release | PASS |
| 53 | continue | CODE_FREEZE_CL286_AMENDMENT_04.md installed bytes verified | PASS |
| 54 | continue | BINDINGS_CL286_TRUTH_v3.json installed bytes verified | PASS |
| 55 | continue | amendment04_deploy.tar installed bytes verified | PASS |
| 56 | continue | RELEASE_INPUTS.json installed bytes verified | PASS |
| 57 | continue | old package including tests preserved | PASS |
| 58 | continue | pre-existing desktop run evidence preserved | PASS |
| 59 | continue | pre-existing report preserved | PASS |
| 60 | continue | pending directory unchanged across package installation | PASS |
| 61 | continue | all pending bytes unchanged by installation | PASS |
| 62 | continue | installation did not repair or modify torn log | PASS |
| 63 | continue | different root derives the same physical disposable log | PASS |
| 64 | continue | alternate controller harness completes observation | PASS |
| 65 | continue | different root fails before append on torn UTF8 | PASS |
| 66 | continue | different root leaves exact torn bytes unchanged | PASS |
| 67 | continue | different root makes no transport request | PASS |
| 68 | continue | different root creates no pending directory | PASS |
| 69 | continue | different root opens no additional role | PASS |
| 70 | continue | documented reconnect harness completes | PASS |
| 71 | continue | actual installed main received documented argv | PASS |
| 72 | continue | reconnect retains stopped-run outcome | PASS |
| 73 | continue | exact missing suffix repaired | PASS |
| 74 | continue | already written torn prefix retained | PASS |
| 75 | continue | original entry number retained | PASS |
| 76 | continue | original acknowledged number retained | PASS |
| 77 | continue | original acknowledged time retained | PASS |
| 78 | continue | exactly one authoritative A1 entry | PASS |
| 79 | continue | pending transaction still exact after reconnect | PASS |
| 80 | continue | reconnect opens no additional role | PASS |
| 81 | continue | reconnect makes no actual external subprocess | PASS |
| 82 | continue | continue confirms ack before refused launch | PASS |
| 83 | continue | continue refusal identifies retained uncertain role | PASS |

## 4. 测试残留清单与删除

规范键按 controller 第 88–89 行表达式独立计算，没有导入控制器；结果为 `bab5f9d644f49b8a`。清理第 1 步前，`bab5f9d644f49b8a` 与 `59d4f7776ca865f2` 两个目录均不存在。清单中的文件按相对路径排序，每项有大小与 SHA-256，另列全部待删子目录。

清单：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision03_checks\PENDING_RESIDUE_INVENTORY.json`。
SHA-256：`74b5413e27c01962d02c5f2e40453185facb13b983f0b5451f60eb0ca6dff034`。
总数：4,377 个子目录，4,394 个文件，11,900,547 字节；与解决核对的三个值全部相同，差异均为 0。

删除前再次验证清单 SHA、完整成员集合、每个文件大小和 SHA、两个保护键仍不存在，以及正式日志 SHA 未变。每个删除目标都解析为此任务 access_log_pending 内的绝对路径，拒绝重解析点；逐项删除清单文件，再逐项删除已空的清单子目录，没有递归删除根目录或处理清单外文件。

清理完成：删除文件 4,394、子目录 4,377；根目录仍存在，直接及递归成员均为空。正式日志只使用 Get-FileHash 计算摘要，未打开供内容检查，未修改或追加：

- 第 1 步前：`f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3`。
- 删除完成后：`f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3`。

完整删除结果：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision03_checks\PENDING_RESIDUE_CLEANUP.json`，SHA-256 `16f5f06f8fb98a2e0c82de017b1a15afd3fbdee8a2613a1b098eee5db62be151`。

## 5. 不符、不能建立之处与审批记录

最终未完成项：无。运行位置、安装目标及四种命令均能从现有代码建立；没有采用替代运行根，也没有扩展生产代码范围。真实服务器环境不在本次验证范围内。

第一次删除请求被自动审批审查拒绝：它认为可见用户消息没有明确授权这批不可逆删除，当时命令未执行，4,394 个文件与 4,377 个子目录全部保留。随后用户明确表示已打开权限并要求继续；在该授权后重新完整校验清单并执行原定删除。历史拒绝状态保存在 PENDING_RESIDUE_BLOCKED.json，最终已完成状态以 PENDING_RESIDUE_CLEANUP.json 为准。没有绕过拒绝，也没有改用归档或其他清理范围。

## 6. 审查证据索引

| 文件 | SHA-256 |
|---|---|
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision03_checks\INPUT_HASHES_BEFORE.json` | `387542dcc71666d2983ad8c56c93040147a66480a9ad80639997a06677f3bd6d` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision03_checks\INPUT_HASHES_AFTER.json` | `a2c28d8b83fb9e256078f3dcea48637e826f777b0b244833bc6265ce544d9c2f` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision03_checks\AMENDMENT04_BEFORE.json` | `b0aacaf22432e9014313f8a4628a24cb98af2f9f552d73b27acf9fe2fa846852` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision03_checks\SCOPE_PROOF.json` | `da568e0db322a8749840b069546e4d87432da3e132584fb490ec3ae8d8f0e5de` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision03_checks\RELEASE_PROCEDURE_BEFORE.md` | `a027155a74e6594ee4ce9eb2c1bf153d8e8a6940add5258fcd4e612cec0c48c4` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision03_checks\RUNTIME_SECTION.md` | `24ad2d1086f76803654d37a16342956fd21e3b0496e4386f2e9130588e5e4d7b` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision03_checks\RELEASE_PROCEDURE.diff` | `de0714d175fd6f72536f42e6b40c902a80128fab024cbb18897fc6086796f256` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision03_checks\PENDING_RESIDUE_INVENTORY.json` | `74b5413e27c01962d02c5f2e40453185facb13b983f0b5451f60eb0ca6dff034` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision03_checks\PENDING_RESIDUE_BLOCKED.json` | `f55f9bacdccd1519c72fb4b71196aa6a5ef2706c0f0878a1ecd828b3f2c73c1e` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision03_checks\PENDING_RESIDUE_CLEANUP.json` | `16f5f06f8fb98a2e0c82de017b1a15afd3fbdee8a2613a1b098eee5db62be151` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\tests\revision03_runtime_root.py` | `d9c5efe6603f1ee08e4aea2850396848fd30517f8b295c8e8d3921d572f268d9` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\revision03_fixture\results.json` | `803347c20055ff5c422282adafc9bc040c9b2cfe20325a0f7cca662e0649a4fa` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\revision03_fixture\attach\attach.alternate.json` | `7c19fb23b2b7c5c648050c962677795a65fa54d86cf5870e8add2bd58cd434d8` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\revision03_fixture\attach\attach.installed.json` | `3d1a695f26f2c9fdc26cebc867bad3488fd1a6b4656f5339cd357d6f8a6d7f6d` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\revision03_fixture\continue\continue.alternate.json` | `c9f182ff66e0d4a0da53119738e8da7b6fadadd3b4658627b6912ab1970d013f` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\revision03_fixture\continue\continue.installed.json` | `1881158b1a9a66014aaf53e588ee96a2e52ab9df8858cfb6b596a38bd446c556` |
