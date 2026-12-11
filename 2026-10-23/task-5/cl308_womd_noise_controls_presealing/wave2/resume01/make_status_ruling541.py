# -*- coding: utf-8 -*-
"""Write the short CL541 adoption record.  Digests and the state line come from files; new file only."""
import datetime
import hashlib
import pathlib
import re

W = pathlib.Path(__file__).resolve().parent.parent
R = W / 'records'
T5 = W.parent.parent


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


ruling = T5 / 'cl541_cl308_hold_script' / 'RULING_CL308_W2_HOLD_SCRIPT_APPROVED.md'
code = T5 / 'cl436_womd_reader_implementation' / 'code' / 'womdr' / 'release.py'
dev33 = T5 / 'cl436_womd_reader_implementation' / 's12' / 'stage' / 'dev33' / 'womdr' / 'release.py'
hold = W / 'resume01' / 's87_hold_review.remote.sh'
check = R / 'RULING541_DEV33_CHECK_OUTPUT.txt'
state = sorted(R.glob('RULING541_STATE_*_OUTPUT.txt'))[-1]
t = state.read_text(encoding='utf-8', errors='replace')
when = re.search(r'^now (\S{19})', t, re.M).group(1)
stage = re.search(r'^stage (\S+) elapsed_s', t, re.M).group(1)
call = re.search(r'^\[ssh_log\] (#\d+)', t, re.M).group(1)
event = 'NO-EVENT' in t

lines = [
    '# CL541 裁定的采用',
    '',
    '写前读钟：%s（+08:00）。执行方。' % datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
    '依据 `%s`（`%s`）。' % (ruling.name, sha(ruling)),
    '',
    '## 一、按住脚本',
    '',
    '- 获批字节：`%s`。摘要已登记在 `HOLD_APPROVED_CL541_PRE_RUN.sha256`。没有发送、没有使用。' % sha(hold),
    '- 只在分区核对不符、且 08 的封存尚未开始时，按送审稿第四节那一行用一次。',
    '- 退 5：先报告，不做别的；那份封存与验收回执即使写着 `passed: true` 也作废，不进入任何后续使用。',
    '- 退 6：报告，由审查方定。',
    '- 退 4、退 7、连接中断、超时：状态不明，只读确认，不重发。',
    '- 用过之后链就结束。任何 `STOP*` 不删、不移，直到审查方逐个点名路径；续跑另审计划与启动器。',
    '',
    '## 二、问题 6 重做',
    '',
    '| 文件 | SHA-256 | 登记的三个检查点与本任务的表 |',
    '|---|---|---|',
    '| `code` 那份 `release.py` | `%s` | 相同 |' % sha(code),
    '| dev33 那份 `release.py` | `%s` | 相同 |' % sha(dev33),
    '',
    '- 核对 11 项、不符 0：`%s`（`%s`）。' % (check.name, sha(check)),
    '- 08 的登记值另与本波 R、V 回执里的身份相同。',
    '- 未核：两份文件的其余部分（字节不同）；',
    '  dev33 的 `receipts.py` 是否仍在同一处用这张表（未点名，没有读）。',
    '- dev33 尚未冻结。它再变，这一项随之重做。总报告里两份都写。',
    '',
    '## 三、现状',
    '',
    '- %s 读（SSH %s）：`%s` 在跑，%s。' % (when, call, stage, '无新事件' if event else '有事件，见原始输出'),
    '- 原始输出：`%s`（`%s`）。' % (state.name, sha(state)),
    '',
    '扫描随本次交付：`COMMAND_SCAN_RULING541_OUTPUT.txt`、`COMMAND_SCAN_RULING541_BODIES_OUTPUT.txt`。',
    '',
]
out = R / 'STATUS_W2_RULING541.md'
with open(out, 'xb') as f:
    f.write('\n'.join(lines).encode('utf-8'))
print(out.name, sha(out))
