# -*- coding: utf-8 -*-
from pathlib import Path
import ast, difflib, hashlib, json, shlex

C = Path(__file__).resolve().parent
T = C.parent
old = (C / 'RELEASE_PROCEDURE_BEFORE.md').read_bytes()
start = old.index('## 运行位置与安装'.encode())
end = old.index('## 后续部署核对'.encode())
previous = old[start:end].decode('utf-8')
intro = previous[:previous.index('**安装顺序。**')]
tail = previous[previous.index('**四种模式的精确命令。**'):]
common = (C / 'program_common.py').read_text(encoding='utf-8')
install = common + '\n' + (C / 'install_body.py').read_text(encoding='utf-8')
restore = common + '\n' + (C / 'restore_body.py').read_text(encoding='utf-8')
ast.parse(install); ast.parse(restore)
post = next(line for line in old.decode('utf-8').splitlines() if line.startswith('& ') and ' --extract-new ' in line)
words = shlex.split(post)
words[3] = str(T / 'release_tools/verify_release_revision01.py')
i = words.index('--extract-new'); del words[i:i+2]
words[words.index('--tree') + 1] = str(T)
post = ' '.join(word if word == '&' or word.startswith('-') or word == 'APPROVAL_SHA_FROM_DISPATCH' or (len(word) == 64 and all(c in '0123456789abcdef' for c in word)) else "'" + word + "'" for word in words)
section = intro + r'''**安装前提与工具位置。** 原第 40–41 行的构建和核对命令都是安装前命令；第 41 行的 `--extract-new` 只用于首次创建核对树。先完成原文要求的独立审批、发行核对和全成员提取核对，确认没有其他本地安装、恢复或控制器进程并发使用这些路径。失败后必须运行下方恢复程序且成功，才能再运行任何控制器命令；不得用安装历史中的控制器充当启动器。远端分离进程正在等待时，只准使用该运行原来的同一冻结、同一绑定重新安装，且下方恢复程序须先在本次隔离测试中证明有效。安装和恢复均不停止、不重启、不发信号、不联系远端运行。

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
''' + install + r'''# CL286_INSTALL_SEQUENCE_END
'@ | & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B - $TaskRoot $ReviewedRelease $VerifiedTree $InstallId $ReleaseInputsSha $ManifestSha $FreezeSha $BindingsV3Sha
if ($LASTEXITCODE -ne 0) { throw 'Installation failed; run restore successfully before any controller command' }
```

**失败后的恢复。** 使用失败那次的安装 ID。恢复先检查原始清单及日志的一致性，并检查所有实际目标/归档。若暂存中断而 JOURNAL 尚未发布，程序先确认六个生产目标仍与 ORIGINAL_STATE 完全一致，再据它建立恢复日志；此时没有开始过生产 rename。若已移动，按归档和实际目标核对 rename 是否已生效，不能仅信最后一次已提交的布尔值。把任何已放入的完整或部分新目标保留在同次历史的 `interrupted_new/`，将已归档原件移回，未移动过的原件保持原位，并逐一验证六目标的原存在性、原文件字节摘要及目录集合。保留暂存残片、原始清单及日志供审查，不清理 pending 或日志。恢复自己的每一步也先持久记 intent、再 rename、再更新；中断后可重新执行相同恢复命令，已完成的再次执行只核对、不改文件。没有开始暂存的极早中断也不触碰生产目标。恢复完成前禁止换 ID 绕过未完成安装；恢复成功后才可用新 ID 重试。

```powershell
$TaskRoot = 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
$InstallId = 'FAILED_INSTALL_ID_FROM_DISPATCH'
@'
# CL286_RESTORE_SEQUENCE_BEGIN
''' + restore + r'''# CL286_RESTORE_SEQUENCE_END
'@ | & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B - $TaskRoot $InstallId
if ($LASTEXITCODE -ne 0) { throw 'Restore failed; do not run any controller command' }
```

**安装后独立核对。** 安装成功且下列核对成功后，才可运行后面的任何控制器命令。若是失败恢复到原版，则须用原版自己的已批准发行/审批/快照/v2 与此相同命令形式核对原任务根，不得拿失败新发行去核对旧版。此处与第 41 行使用相同的固定 release、approval、snapshot、v2 及摘要；只改为保留 verifier，删除 `--extract-new`，把 `--tree` 设为规范任务根。本次测试只验证参数，不运行核对器。

```powershell
# CL286_POST_INSTALL_VERIFY
''' + post + r'''
if ($LASTEXITCODE -ne 0) { throw 'Installed verification failed; do not run any controller command' }
```

''' + tail
new = old[:start] + section.encode('utf-8') + old[end:]
require_prefix = b''.join(old.splitlines(keepends=True)[:47])
assert new.startswith(require_prefix)
assert new[new.index('## 后续部署核对'.encode()):] == old[end:]
(T / 'RELEASE_PROCEDURE_AMENDMENT_04.md').write_bytes(new)
(C / 'RUNTIME_SECTION.md').write_bytes(section.encode('utf-8'))
(C / 'RELEASE_PROCEDURE.diff').write_bytes(''.join(difflib.unified_diff(
    old.decode('utf-8').splitlines(keepends=True), new.decode('utf-8').splitlines(keepends=True),
    fromfile='aaa43da9/RELEASE_PROCEDURE_AMENDMENT_04.md', tofile='revision04/RELEASE_PROCEDURE_AMENDMENT_04.md')).encode('utf-8'))
print(json.dumps(dict(procedure_sha256=hashlib.sha256(new).hexdigest(), prefix47_unchanged=True, suffix_unchanged=True)))
