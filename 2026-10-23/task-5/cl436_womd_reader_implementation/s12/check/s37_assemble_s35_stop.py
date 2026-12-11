"""CL436 supplement 12: create the S35 stop report at the task root, exclusively; never overwrites."""
import hashlib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent.parent
OUT = S.parent / 'STOP_REPORT_CL436_SUPPLEMENT_12_S35.md'
FENCE = '~~~~~~'
NOTE = '''
## 6 破坏性命令扫描怎么读（原文在附三）

范围：主会话与复审工作流两个代理的记录，2026-11-23 01:10:08（UTC+08:00，上次交付的扫描之时）至本次扫描时；命令里点名、位于 s12 的 check、remote、build、tests 下的脚本正文。

- 删除、移动、终止进程：命令里 0 处。脚本正文里两个 DELETE 命中，一个是上一份说明文字里的 `del `，一个是已部署测试脚本里删列表切片的 `del sys.argv[...]`。OVERWRITE 一处是 S35 里一条锚点的文字（`shutil.copytree`），不执行。
- 命令里的 11 处重定向：本任务的新记录，以及向本会话自己的记忆文件追加（其中两行是追加内容里的文字）。
- 对已交付文件与已运行的核对脚本的写入：0 处。22 个文件重算摘要，差异 0，其中含 S35 脚本本身。
- 命令里的远端调用 0 次。扫描看不到已在运行的轮询与等待脚本内部的发送。
- 第 6 项的 1 次就是 S35 的返回码 1。
- 扫描之后只有：本报告草稿与组装脚本的写入（草稿在交付前改过一处代码块里误带的反斜线）、组装、发送、记忆更新。
'''
PARTS = [('附一：S35 第一次输出', 'S35_gap_review_findings.txt'),
         ('附二：诊断（只打印，不下判断）', 'ERR_S35_anchor_diagnostic.txt'),
         ('附三：破坏性命令扫描原始输出', 'S36_scan_s35_stop.txt')]
ONLY_PATH = ('S32_cl542_open_points.txt', 'S33_workflow_scope.txt', 'S34_review_record.txt', 'A02_review_closures.txt',
             'A02_review_blocker.txt', 'B07_build_gaps_r2.txt', 'ERR_B07_anchor_diagnostic.txt',
             'D10_build_gaps_r2_vs_r2b.diff', 'B07b_build_gaps_r2.txt', 'SSH_s11_r10_wait_formal_cohort.txt',
             'D11_s26_vs_s33.diff', 'D12_s30_vs_s36.diff')


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


need(not OUT.exists(), 'output exists')
text = (S / 'src/STOP_BODY_12_S35.md').read_text(encoding='utf-8').rstrip('\n') + '\n' + NOTE
text += '\n---\n\n## 记录（未内嵌）\n\n'
for name in ONLY_PATH:
    text += '- `s12\\records\\%s` `%s`\n' % (name, hashlib.sha256((S / 'records' / name).read_bytes()).hexdigest())
for title, name in PARTS:
    raw = (S / 'records' / name).read_bytes()
    body = raw.decode('utf-8', 'replace').replace('\r\n', '\n').rstrip('\n')
    need(FENCE not in body, 'fence inside ' + name)
    text += '\n## %s（`s12\\records\\%s`，`%s`）\n\n%stext\n%s\n%s\n' % (
        title, name, hashlib.sha256(raw).hexdigest(), FENCE, body, FENCE)
data = text.encode('utf-8')
with open(str(OUT), 'xb') as f:
    f.write(data)
need(OUT.read_bytes() == data, 'written bytes differ')
print(hashlib.sha256(data).hexdigest(), len(data), OUT.name)
