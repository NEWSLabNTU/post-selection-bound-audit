# NDPNet S5 正控状态页（给主线总表判读）

Tier 1 - 若有错，主线总表会按错的 S5 状态判读，T1 放行件的〔S5〕三格也会填错；首读之前都能改正 [N01]。
Action: none

科研（11），写于 2026-12-24 13:22，台北时间。照统筹 12-24 验收第 1 条 [C01]。**本页只有状态、个数和摘要，没有 S5 的任何数值**；数值只在本机受限目录，不发统筹，不进台账 [C01]。首读没有批。

## 状态行

`NDPNet S5 正控 E9-S5-125705-p01：已完成，三路退出码 0；107 组收齐；收货 receive5 通过；内容回执 receipt_p01 通过；投影回执 18,890 字节，摘要 25ddde0a…；统筹 12-24 已验收收货。数值无人读过。`

## 逐项

| 项 | 结果 | 依据 |
|---|---|---|
| 号 | E9-S5-125705-p01 | [C02] |
| 起止 | 12-22 21:12:19 起；12-24 11:37:08（B）、11:37:11（A）、11:37:26（C）止，由退出记录的 start_ns、end_ns 换算 | [C03][C04][C05] |
| 退出码 | 三路都是 0 | [C03][C04][C05] |
| 组数 | 合计 107：A 36、B 36、C 35 | [C06][C25][C26][C27] |
| 收货 | receive5.py（b11cd40f…）通过：三路退出码、107 组、20 个桶的使用记录、E9.json 2,235,869 字节，摘要 ac384d0f…，与 C 路合并时记下的封签相同 | [C07][C02][C06][C08][C09] |
| 取回 E9.json | 241 上只读取回一次（#11460），本机解码后字节数和摘要与收货相同 | [C10][C11] |
| 内容回执 | receipt_p01.py（943b62d9…，12-22 的计划）通过 | [C12][C13][C14] |
| 回执核了什么（读代码） | 107 行按登记顺序；每颗 5,858 窗、3,247 个可评窗；S5 自带的三项自证；24 个故障事件，每个都须是对照收、变异拒；两个有向端点；各项诊断齐全；回执本身不认证、不放行 | [C15][C16][C17][C18][C19][C20] |
| 投影回执 | `restricted_pc\S5_PROJECTION.json`，18,890 字节，一行，摘要 25ddde0a…。其中 closed 是收货记录 #11449 的输出摘要 736dfa05…，restricted 是 E9.json 的摘要 ac384d0f… | [C13][C21] |
| T1 要用的字段 | 与 kit05 bind_pc 写死的号、包、授权件逐项相同；107 行、24 个事件；三个标志都是 False | [C22][C23] |
| 验收 | 统筹 12-24 收下 S5 收货，并让我出内容回执 | [C24] |
| 241 上 S5 根目录 | 收货时已无进程 | [C28] |

## 这一页不说的

- **不含科学判读。** S5 的逐行、事件、诊断、合并结果都没人读过，也没有打印；内容回执只核结构和字段齐全，以及 S5 自报的自证和故障事件形式，不评好坏。“退出码 0”和“回执通过”都不等于正控在科学上的结论。
- **数值文件只在本机受限目录**：`T5\cl1329_keyan11\ndp_s5_port\l241\restricted_pc\` 下的 E9.json 和 S5_PROJECTION.json 两份。正式起跑时把 S5_PROJECTION.json 原样放进正式根的 launch/；T1 只读其中的 rows、events，并核 closed、restricted 两个摘要 [C29]。

```claims
C01 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 4 | contains "S5 的状态行写一页给主线总表判读；数值不发我，不进台账。"
C02 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receive5_run01.txt | 1 | contains "{"attempt": "E9-S5-125705-p01", "buckets": 20, "e9_bytes": 2235869"
C03 | line | T5\cl1329_keyan11\ndp_s5_port\l241\collect_end_s5_call01.txt | 4 | contains ""end_ns": 1798083431535235081, "lane": "A", "maxrss_kib": 10840560, "pid": 2099191, "rc": 0, "start_ns": 1797945139718817439"
C04 | line | T5\cl1329_keyan11\ndp_s5_port\l241\collect_end_s5_call01.txt | 62 | contains ""end_ns": 1798083428298906372, "lane": "B", "maxrss_kib": 10848364, "pid": 2099193, "rc": 0, "start_ns": 1797945139720959143"
C05 | line | T5\cl1329_keyan11\ndp_s5_port\l241\collect_end_s5_call01.txt | 120 | contains ""end_ns": 1798083446312884521, "lane": "C", "maxrss_kib": 10833736, "pid": 2099192, "rc": 0, "start_ns": 1797945139718827841"
C06 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receive5_run01.txt | 1 | contains ""groups": 107, "lanes": {"A":"
C07 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\receive5.py | b11cd40f426367d07e5a60492a1151d8229129eca3ee5a0d9406f0f91863f014
C08 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receive5_run01.txt | 1 | contains ""e9_sha256": "ac384d0f8e68f6bbb7967d5a69d80fcbb456c1e8a99b4f6e44a2970a31073c27", "groups": 107"
C09 | line | T5\cl1329_keyan11\ndp_s5_port\l241\collect_end_s5_call01.txt | 173 | contains ""groups":107,"lane":"C","seal":"ac384d0f8e68f6bbb7967d5a69d80fcbb456c1e8a99b4f6e44a2970a31073c27","t":"reduced""
C10 | line | T5\cl1329_keyan11\ndp_s5_port\l241\fetch_e9_01_call01.txt | 7 | contains "[ssh_log] #11460 host=10.4.42.241 rc=0"
C11 | line | T5\cl1329_keyan11\ndp_s5_port\l241\decode_e9_01_run01.txt | 1 | contains "E9.json 2235869 ac384d0f8e68f6bbb7967d5a69d80fcbb456c1e8a99b4f6e44a2970a31073c27 record 11460"
C12 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\receipt_p01.py | 943b62d99f20db8627422a132595fd0c9908701560bb26cded5ced88278cb2fa
C13 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 2 | contains "S5_PROJECTION.json bytes 18890 sha256 25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471 lines 1"
C14 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 5 | contains "RESULT PASS"
C15 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receipt_p01.py | 78 | contains "need(len(rows) == len(passing) == len(tables) == len(plan) == len(set(plan)) == 107)"
C16 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receipt_p01.py | 88 | contains "need(c['seed'] == a and c['n'] == 5858 and c['n_eligible'] == 3247)"
C17 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receipt_p01.py | 76 | contains "need(s['proof'] == dict(oracle_agrees=True, cv_both=True, faults_covered=True))"
C18 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receipt_p01.py | 105 | contains "pos == 'control_accepted' and neg == 'mutation_rejected'"
C19 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receipt_p01.py | 110 | contains "need(len(events) == 24 and {(i, k) for i, k, *_ in events} == expected)"
C20 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receipt_p01.py | 140 | contains "diagnostics=result, zero_proven=False, certified=False, release=False)"
C21 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 1 | contains "record 11449 closed 736dfa05751b06dec976f6c88384154369c749bed7c64fab1853f517a23b19e2 restricted ac384d0f8e68f6bbb7967d5a69d80fcbb456c1e8a99b4f6e44a2970a31073c27"
C22 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 4 | contains "T1_FIELDS match=True rows_107=True events_24=True closed=True restricted=True flags_false=True hex=True"
C23 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01.py | ff2e0fef9dfa33c5ca168c6acd8ee974248fcf1bf852c48c204bb0d8791d2ac6
C24 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 4 | contains "照你 12-22 的计划用 receipt_p01.py 核 S5 内容，出投影回执"
C25 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receive5_run01.txt | 1 | contains ""first_group_s": 3852.405421684, "groups": 36,"
C26 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receive5_run01.txt | 1 | contains ""first_group_s": 3850.78015873, "groups": 36,"
C27 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receive5_run01.txt | 1 | contains ""groups": 35"
C28 | line | T5\cl1329_keyan11\ndp_s5_port\l241\collect_end_s5_call01.txt | 234 | contains "PROC 0"
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 334 | contains "p = parse((root / 'launch/S5_PROJECTION.json').read_bytes())"
N01 | nocode | 分级说明，不断言代码
```
