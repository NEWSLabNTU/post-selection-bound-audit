# -*- coding: utf-8 -*-
"""Status record for the seed-08 seal / acceptance check preparation, built from saved outputs (no hand-copied digest).

usage: make_seal_prep_status.py MAP_RESULT ATTACK_RESULT     the two Workflow task output files (JSON)
Copies both workflow results into records/ as new files, then writes STATUS_W2_SEAL_CHECK_PREP.md.
"""
import datetime
import hashlib
import json
import pathlib
import re
import sys

W = pathlib.Path(__file__).resolve().parent.parent
R = W / 'records'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    return p.read_text(encoding='utf-8', errors='replace').replace('\r', '')


def newfile(name, data):
    p = R / name
    with open(p, 'xb') as f:
        f.write(data)
    return p


mp = newfile('SEAL_ACCEPT_MAP_WORKFLOW_RESULT.json', pathlib.Path(sys.argv[1]).read_bytes())
at = newfile('SEAL_CHECK_ATTACK_WORKFLOW_RESULT.json', pathlib.Path(sys.argv[2]).read_bytes())
attack = json.loads(text(at))['result']


def out(name):
    p = R / name
    return '`%s`（`%s`）' % (name, sha(p))


def grab(name, pattern):
    m = re.findall(pattern, text(R / name), re.M)
    return m[-1] if m else '（未找到）'


pre = R / 'SEAL_CHECK_PRE_RUN.sha256'
lines = [
    '# CL477 第二波：种子 08 封存与验收核对的准备',
    '',
    '写前读钟：%s（+08:00）。本文件不批准任何启动；这些脚本只读，08 的读取在链结束之后。' % datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
    '',
    '## 1 冻结的文件',
    '',
    '`SEAL_CHECK_PRE_RUN.sha256`（`%s`），逐行：' % sha(pre),
    '',
    '```',
] + text(pre).strip().split('\n') + [
    '```',
    '',
    '- 远端：`s91_seal_accept_02.template.sh`，只读；只回传摘要、大小、计数、无场景的日志行；两份回执只在其 '
    '`fail_samples` 为空时以 base64 回传；不读分片字节，不传清单行、分片名、场景号。',
    '- 本机：`check_seal_03.py`（在 `check_seal.py` 上做 13 处替换，差异原样印在输出开头）。67 项核对；预期值全部从文件读出：'
    '`review_binding_now/RAW.txt` 的 D 行、本地 R/V/钉副本、第二波 common 的常量、`ARCHIVE_WAVE1.json`、十个分区核对的输出。',
    '',
    '## 2 演练（种子 07 的存档封存，241 上只读）',
    '',
    '| 读取 | SSH | 核对 | 结果 |',
    '|---|---|---|---|',
    '| %s | %s | %s | %s |' % (out('SEAL_REHEARSAL_20261007_FETCH_OUTPUT.txt'),
                              grab('SEAL_REHEARSAL_20261007_FETCH_OUTPUT.txt', r'^\[ssh_log\] (#\d+)'),
                              out('SEAL_REHEARSAL_20261007_CHECK_OUTPUT.txt'),
                              grab('SEAL_REHEARSAL_20261007_CHECK_OUTPUT.txt', r'^(checks \d+, different \d+)$')),
    '| 同上 | 同上 | %s | %s；%s |' % (out('SEAL_REHEARSAL_20261007_CHECK_02_OUTPUT.txt'),
                                   grab('SEAL_REHEARSAL_20261007_CHECK_02_OUTPUT.txt', r'^(checks \d+, different \d+)$'),
                                   grab('SEAL_REHEARSAL_20261007_CHECK_02_OUTPUT.txt', r'^(self-test mutations .*)$')),
    '| %s | %s | %s | %s；%s |' % (out('SEAL_REHEARSAL_20261007_FETCH_02_OUTPUT.txt'),
                                  grab('SEAL_REHEARSAL_20261007_FETCH_02_OUTPUT.txt', r'^\[ssh_log\] (#\d+)'),
                                  out('SEAL_REHEARSAL_20261007_CHECK_03_OUTPUT.txt'),
                                  grab('SEAL_REHEARSAL_20261007_CHECK_03_OUTPUT.txt', r'^(checks \d+, different \d+)$'),
                                  grab('SEAL_REHEARSAL_20261007_CHECK_03_OUTPUT.txt', r'^(self-test mutations .*)$')),
    '',
    '## 3 按说明 02 第 2 版 B 节自行处理的两项（单列）',
    '',
    '**案例 5（核对脚本的解析）。** 第一次输出 %s 只有一项不符：`S4 manifest kinds`。诊断 %s 只印原始值：远端 awk 把整段 '
    '`"kind":"HEADER.json"` 印出，解析按裸名 `HEADER.json` 取。计数本身（4×10、51492）正是预期。修正另存 `check_seal_02.py`，'
    '只改这一行，预期值不动，不再向服务器发送，在已存输出上只再跑一次：%s。差异见该输出开头。'
    % (out('SEAL_REHEARSAL_20261007_CHECK_OUTPUT.txt'), out('SEAL_REHEARSAL_20261007_DIAG_KINDS_OUTPUT.txt'),
       out('SEAL_REHEARSAL_20261007_CHECK_02_OUTPUT.txt')),
    '',
    '**案例 6（代理调用扫描）。** %s 报一处 OUTSIDE：综述代理的 `SubagentHandback`，即代理交回最终文字的通道，与 '
    '`StructuredOutput` 同一角色，不读文件、不检索。修正另存 `scan_agent_calls_04.py`，只把它与 `StructuredOutput` 同等看待；'
    '每次 Read、Grep 仍按同一份点名清单比较。再跑一次：%s。这一处是否算越界，请审查方裁定。'
    % (out('AGENT_SCAN_SEALPREP_wf_bbcdb194-5fd_OUTPUT.txt'), out('AGENT_SCAN_SEALPREP_wf_bbcdb194-5fd_04_OUTPUT.txt')),
    '',
    '另一工作流的扫描：%s。' % out('AGENT_SCAN_SEALPREP_wf_cd2f1bed-268_OUTPUT.txt'),
    '',
    '## 4 只读审查工作流（4 个视角 + 各 1 个反驳者）',
    '',
    '原始结果：%s；映射工作流：%s。' % (out(at.name), out(mp.name)),
    '',
    '| 视角 | 编号 | 类别 | 反驳者 | 处理 |',
    '|---|---|---|---|---|',
]
handled = {('false-fail-08', 'F1'): '程序：08 只在看门脚本报 chain_ended 之后读取（写进 `fetch_seal_02.py` 文首）',
           ('false-pass-08', 'F1'): '`check_seal_03.py` 改动 d', ('false-pass-08', 'F5'): '`check_seal_03.py` 改动 e',
           ('robustness', 'F1'): '`check_seal_03.py` 改动 b、f', ('robustness', 'F2'): '`check_seal_03.py` 改动 b',
           ('remote-script', 'F1'): '虽被驳回，仍改：模板 _02 只传守卫刻、未查事件只计数（改动 c）',
           ('false-pass-08', 'F6'): '驳回；已核启动器 `now()` 带 `+0800`，可解析'}
for L in attack:
    v = dict((x['id'], x) for x in (L.get('verdicts') or {}).get('verdicts', []))
    for f in L['findings']:
        real = v.get(f['id'], {}).get('real')
        lines.append('| %s | %s | %s | %s | %s |' % (L['lens'], f['id'], f['severity'], '成立' if real else '驳回',
                                                    handled.get((L['lens'], f['id']), '不改' if not real else '（未处理）')))
lines += [
    '',
    '## 5 种子 08 的读取程序',
    '',
    '1. 等看门脚本的读数出现 `chain_ended`（`CHAIN_ENDED.json` 已在）。只见验收 rc 不读：启动器在链退出后至多一个 30 秒间隔才写这份记录。',
    '2. 先核 `SEAL_CHECK_PRE_RUN.sha256`；再 `fetch_seal_02.py 20261008` 一次，不重发（退 4、7 或断线算状态不明，只读确认）。',
    '3. `check_seal_03.py 20261008 <目录> --self-test`。任何 DIFFERENT：照第 1 条存下第一次输出、停下报告，不改脚本、不换比较法。',
    '4. 封存或验收失败时，远端脚本不传回执，只传计数、摘要与日志行（CL539 第 5 条）。',
    '',
    '## 6 演练没走到、只在 08 上才走的分支',
    '',
    '- A2 的回执文件时间上下界；A4 与十个分区核对的比对；V2；S7“钉绑定本种子”；G2 从封存开始到验收结束的守卫区间；'
    '`CHAIN_W2B` 为 `1 1 0`；`CHAIN_ENDED` 的解析。审查工作流专门看了这些分支（第 4 节）。',
    '',
    '## 7 未核',
    '',
    '- 分片字节与内容（约 35 GB；封存与验收各自重算过）；身份映射的行；CL250 账本三个文件与检查点（封存只抄常量；验收自己算了账本摘要）；'
    '封存时刻的代码字节（只有读取时）；读数之间的 STOP / YIELD。',
    '- 仍在用的分区读取模板 s89 照旧传 `"event": "guard` 开头的整行；未查事件至今 0 次（各分区核对）。若出现，其报错文本可能带别的进程的命令行；s89 不改，记在这里。',
    '',
]
out_p = R / 'STATUS_W2_SEAL_CHECK_PREP.md'
with open(out_p, 'xb') as f:
    f.write('\n'.join(lines).encode('utf-8'))
print(mp.name, sha(mp))
print(at.name, sha(at))
print(out_p.name, sha(out_p))
print('\n'.join(lines))
