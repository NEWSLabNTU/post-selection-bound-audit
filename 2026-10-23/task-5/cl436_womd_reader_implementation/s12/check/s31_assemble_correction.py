"""CL436 supplement 12: create correction 01 of the ssh-collision stop report at the task root, exclusively."""
import hashlib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent.parent
OUT = S.parent / 'CORRECTION_01_CL436_STOP_REPORT_SSH_COLLISION.md'
FENCE = '~~~~~~'
NOTE = '''
## 6 破坏性命令扫描怎么读（原文在附录）

范围：主会话与审计工作流六个代理的记录，2026-11-23 00:41:14（UTC+08:00，上次交付的扫描之时）至本次扫描时；命令里点名、位于 s12 的 check、remote、build、tests 下的脚本正文。扫描之后只有组装本文件、发送与记忆更新。

- 删除、移动、终止进程：0 处。第 1 项的 DELETE 是一条只读 `grep` 的检索式里含有 `del `；第 2 项的 DELETE 是上一份报告说明文字里的同一个词。
- 第 2 项的 OVERWRITE 是早已部署的 `t33_t3.py` 向它自己的新目录 `copytree`，本段没有运行它。
- 命令里的 4 处重定向都是向本会话自己的记忆文件追加。
- 对核对脚本的改动 1 处：`s29_audit_findings.py` 在**第一次运行之前**改了一行里的一个无用表达式（`63 if False else 111` 改为 `111`），比较的项目与预期不变；运行前后摘要相同（S29）。
- 第 6 项 1 次：一个代理的 Grep 用了不支持的正则（前瞻），报语法错；它在同一点名目录里改用简单检索式。不是拒绝访问。另有几次 Grep 输出过长，由工具自动存进本会话自己的记录目录，代理没有打开。
- 本段命令里的远端调用 0 次。已在运行的等待与 15 分钟轮询不在扫描之内。
- 已交付或已定稿的 20 个文件重算摘要，差异 0。
- 工作流的依据：补充 12 原文写了不用工作流与子代理；用户此后在本会话中多次明确许可本任务使用子代理与多代理编排，本轮另由系统开启了 ultracode。本段只用于只读审计。
'''
ONLY_PATH = ('S24_phase_peak_kept.txt', 'S25_entry_argument_order.txt', 'S26_workflow_scope.txt', 'S28_audit_record.txt',
             'S29_audit_findings.txt', 'A01_audit_kept_found.txt', 'A01_audit_kept_check.txt', 'A01_audit_bound_found.txt',
             'A01_audit_bound_check.txt', 'A01_audit_release_found.txt', 'A01_audit_release_check.txt', 'D09_s22_vs_s30.diff')
APPENDIX = 'S30_scan_correction.txt'


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


need(not OUT.exists(), 'output exists')
text = (S / 'src/CORRECTION_BODY_STOP_SSH_01.md').read_text(encoding='utf-8').rstrip('\n') + '\n' + NOTE
text += '\n---\n\n## 记录（未内嵌）\n\n'
for name in ONLY_PATH:
    text += '- `s12\\records\\%s` `%s`\n' % (name, hashlib.sha256((S / 'records' / name).read_bytes()).hexdigest())
raw = (S / 'records' / APPENDIX).read_bytes()
body = raw.decode('utf-8', 'replace').replace('\r\n', '\n').rstrip('\n')
need(FENCE not in body, 'fence inside ' + APPENDIX)
text += '\n## 附录：破坏性命令扫描原始输出（`s12\\records\\%s`，`%s`）\n\n%stext\n%s\n%s\n' % (
    APPENDIX, hashlib.sha256(raw).hexdigest(), FENCE, body, FENCE)
data = text.encode('utf-8')
with open(str(OUT), 'xb') as f:
    f.write(data)
need(OUT.read_bytes() == data, 'written bytes differ')
print(hashlib.sha256(data).hexdigest(), len(data), OUT.name)
