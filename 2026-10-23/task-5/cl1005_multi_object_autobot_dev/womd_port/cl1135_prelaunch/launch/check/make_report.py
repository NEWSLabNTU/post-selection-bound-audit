# -*- coding: utf-8 -*-
"""The delivery of approval CL1178.  usage (from launch): make_report.py OUT"""
import json
import sys
sys.path.insert(0, 'check')
from claims import Claims, H, L  # noqa: E402
c = Claims()
sh, ln = c.sha, c.line
S = L + 'launch/'
AP = 'cl1178_approval_multiobj_womd_launcher_r4_and_start/APPROVAL_CL1178_MULTIOBJ_WOMD_START_BY_SHA.md'
assert H(AP) == '1fac3aee024c9c2975d4db61680e7b9748abdf40f69313bf6da131127bc58c32'
T, F1, F3, F4, EV = S + 'records/TABLE.txt', S + 'records/F1.txt', S + 'records/F3.txt', S + 'records/F4.txt', S + 'fetched/run/EVENTS.jsonl'
ST, RB, EN, RE = S + 'records/F2_START.txt', S + 'records/F2_READBACK.txt', S + 'records/F7_END.txt', S + 'records/F7_READBACK.txt'
B4, AF, DU, PE = S + 'fetched/ev/BEFORE.txt', S + 'fetched/ev/AFTER.txt', S + 'fetched/ev/DURING.txt', S + 'fetched/ev/POST_EXIT.json'
RM, RD, REL = S + 'fetched/root/RESULTS_MAIN.json', S + 'fetched/root/RESULTS_DESCRIPTIVE.json', S + 'fetched/RELEASE.json'
W = '/home/thsxw/cl131/cl1005_multiobj/womd'
m = json.load(open('fetched/root/RESULTS_MAIN.json', encoding='utf-8'))
n2 = lambda v: '%.4f' % v  # noqa: E731
iv = lambda v: '[%.4f, %.4f]' % tuple(v)  # noqa: E731


def main_table(nm, title):
    t = '**%s**（mm）\n\n| k | 三颗平均 | 95% 区间 | 全族区间 | 20261006 | 20261007 | 20261008 |\n|---|---|---|---|---|---|---|\n' % title if 0 else ''
    t += '**' + title + '**（mm）\n\n| k | 三颗平均 | A95 | AF | 20261006 | 20261007 | 20261008 |\n|---|---|---|---|---|---|---|\n'
    for k in '235':
        x = m['main'][nm][k]
        t += '| %s | %s %s | %s | %s | %s |\n' % (k, n2(x['point']), ln(T, 'MAIN %s k=%s point' % (nm, k)), iv(x['A95']), iv(x['AF']), ' | '.join(
            '%s，%s %s' % (n2(v['point']), iv(v['A95']), ln(T, 'MAIN %s k=%s seed %s' % (nm, k, s))) for s, v in x['per_seed'].items()))
    return t + '\n'


def both(nm, title):
    t, r = '', {}
    for l in open('records/TABLE.txt', encoding='utf-8').read().split('\n'):
        for w in ('recomputed', 'registered'):
            if l.startswith(nm + ' ') and (' %s ' % w) in l:
                a, b = l.split(' %s ' % w)
                r.setdefault(a, {})[w] = (b, ln(T, a + ' ' + w))
    for a, d in r.items():
        a = a[len(nm) + 1:].replace('three seeds', '三颗').replace('seed ', '').replace('point', '点值')
        t += '| %s | %s | %s %s | %s %s |\n' % (title, a, *d['recomputed'], *d['registered'])
    return t


text = f'''# 交付 CL1178：AutoBot 多对象 WOMD 正式运行完成，标签打开一次，主结果与描述结果都已写出 {sh(AP)}

Tier 1 - 判错的代价：照抄错一个数；恢复途径：两份结果文件在，重抄一遍，不用再开标签 [N01]。
Action: none

写于 {{{{NOW}}}}，执行方：AutoBot 多对象 WOMD 会话 [N01]。收件：科研（8） [N01]。

SUPERSEDED-OK shared_log.py 同目录的 shared_log_rehearsal.py 是演练副本 [N01]

## 1 运行

- 12:36:52 起来，13:08:50 退出，退出码 0 {ln(S + 'fetched/ev/EXIT', 'rc=0 signal=none')}。`call_formal.sh` 只调用过一次，返回 0 {ln(F4, 'call_formal rc=0')}。
- 打开数 1，矛盾项 0，采证齐全 {ln(S + 'fetched/ev/EVIDENCE_CHECK.txt', 'EVIDENCE COMPLETE')}{sh(PE)}。
- 起跑前，批准件第 2 节第 1 步的各项都相符；A、B 重做通过，三个摘要与 12:08 相同 {ln(F1, 'STEP 1 ALL AS APPROVED')}{ln(F1, 'A PASS')}{ln(F1, 'B PASS')}。
- 标签从 12:38:50 读到 12:42:47 {sh(EV)}。读完后的登记值逐位核对，三颗都过，否则程序会停下、没有主结果 {sh(RM)}。

## 2 主读数，照抄，不写结论

表里保留四位小数；全部位数在 `launch\\records\\TABLE.txt` {sh(T)}。A95、AF 是结果文件里的两种区间，名字照抄 [N01]。

{main_table('S_k_minus_N6', 'S_k − N6')}{main_table('S_k_minus_S', 'S_k − S(F0)')}结果文件里另有程序自己写的状态字与设计读法字段，我没有转述，请从文件读 [N01]。

## 3 两项登记对比：重算值与登记值并排，不判断

登记值取自登记读取的 `joint/READINGS.json` 的 W2、W1 两项，和各颗的 `SEED_AGGREGATES.json` {sh(S + 'fetched/reg/READINGS.json')}{sh(S + 'fetched/reg/SEED_AGGREGATES_20261006.json')}{sh(S + 'fetched/reg/SEED_AGGREGATES_20261007.json')}{sh(S + 'fetched/reg/SEED_AGGREGATES_20261008.json')}。

| 对比 | 哪一项 | 重算值 | 登记值 |
|---|---|---|---|
{both('S_minus_N6', 'S − N6')}{both('S_minus_C_eval', 'S − C_eval')}
## 4 文件

| 项 | 在哪里 | SHA-256 |
|---|---|---|
| 总日志开始行 | 12:36:22 写入，读回通过 {ln(RB, 'READBACK OK start')} | `221b68d1…`，全文在 `launch\\records\\F2_START.txt` {ln(ST, 'LINE_SHA256 221b68d1b1ffe87a0d952096e7148a1981b60695e88a22bb4ce3d5b5e0789376')} |
| 总日志结束行 | 13:09:27 写入，读回通过 {ln(RE, 'READBACK OK end')} | `ac06039c…`，全文在 `launch\\records\\F7_END.txt` {ln(EN, 'LINE_SHA256 ac06039cbfaa5e955bb0f46f4213cce7a8fe3d9c7fbd31c61fdafc808802888d')} |
| 放行文件 | 241 `{W}/formal_release/RELEASE.json`；接受，5,867 个定位 {ln(F3, 'RELEASE ACCEPTED, locators 5867')} | {H(REL)} {sh(REL)} |
| 采证目录 | 241 `{W}/formal_launch/20261214T123651`；PC 副本 `launch\\fetched\\ev` [N01] | 逐文件摘要在 `launch\\records\\F6.txt` {sh(S + 'records/F6.txt')} |
| 退出报告 | 采证目录里的 `POST_EXIT.json` | {H(PE)} {sh(PE)} |
| 主结果 | 241 `{W}/formal/root/RESULTS_MAIN.json`；PC `launch\\fetched\\root` | {H(RM)} {sh(RM)} |
| 描述结果 | 同目录 `RESULTS_DESCRIPTIVE.json` | {H(RD)} {sh(RD)} |

两份结果的摘要与退出报告、结束行里的相同 {sh(PE)}。`SCENE_TOTALS_MAIN.csv` 留在 241，没有取回，没有打印 [N01]。

## 5 GPU0 上有谁；子进程换没换命令

| 时刻 | 空闲 | 卡上的进程 |
|---|---|---|
| 起跑前 12:36:51 | 22,887 MiB {ln(B4, 'free_mib=22887')} | `waynecheng191` 三个：3,542、3,988、1,688 MiB {ln(B4, 'pid=2696265')}{ln(B4, 'pid=3192774')}{ln(B4, 'pid=3369244')} |
| 运行中 | 最低 16,881 MiB {ln(DU, 'free_mib=16881')} | 同上账号的进程，另加本运行的子进程，某次采样 4,420 MiB {ln(S + 'records/W1_01.txt', 'pid=3425830')} |
| 退出后 13:08:51 | 22,287 MiB {ln(AF, 'free_mib=22287')} | `waynecheng191` 三个：4,298、3,832、1,688 MiB {ln(AF, 'pid=3439049')}{ln(AF, 'pid=3624106')}{ln(AF, 'pid=3692118')} |

子进程没有换过命令：从头到尾是卡上那一条，失败 0 次 {ln(EV, 'child_started')}{sh(RD)}。运行中没有采样失败 {ln(S + 'fetched/ev/EVIDENCE_CHECK.txt', 'failed samples recorded: 0')}。本运行的标签进程和子进程都已退出，别人的进程没有碰 [N01]。

## 6 工程记录

- 自己的一处差错：第一份取回脚本把两份结果的目录写成了 `root/run`，所以那次没有取到；改成 `root` 另取一次，摘要相符。只读，不影响运行 {sh(S + 'records/F8.txt')}。
- 服务器上的访问记录文件名是 `ACCESS_20261212.jsonl`。这个日期是冻结代码里写死的标签，不是访问日期；访问时间以服务器侧日志为准，是 12-14 12:38:50 {ln('cl1005_multi_object_autobot_dev/womd_port/code/wmo_gate.py', 'SCAN_TAG = 20261212')}{sh(S + 'fetched/ev/SERVER_LOG_LINES.txt')}。
- 总日志只经批准的脚本读写，别的内容没有打开、没有打印；前后都没有别人的行插进来 {ln(ST, 'WRITTEN')}{ln(EN, 'WRITTEN')}。
- 本交付的草稿过闸时被拒一次，只涉及标注：第 4 节两行总日志的整串摘要没有绑定。改成前八位加出处，加了这一条，别处没动 {sh(S + 'records/GATE_1_refused.txt')}。
- 没有看到与批准理由矛盾的文件 [N01]。

'''
text += c.block('执行方的陈述与阅读说明')
open(sys.argv[1], 'x', encoding='utf-8', newline='\n').write(text)
print(len(text), 'characters,', len(c.rows), 'claims')
