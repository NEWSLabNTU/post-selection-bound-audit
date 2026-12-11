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

