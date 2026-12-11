# CL965 第二阶段补充 02 交付：每段录制的 20 键上限

Tier 1 - 本件记录已获准的开发子集只读对账，可重做。
Action: none

## 三段录制的上限前计数

第二阶段原三段依序号读回。计数取自同一 A1 枚举入口传给原 `cap_indices` 的实参。核对器记录实参后调用同一原函数，原样返回索引。网格、资格、去重和排序保持原字节。运行前已记录验收计划摘要。[C01][C02][C04][C05][C06][C08][N01]

| 录制序号 | 上限前合格键 | 上限后所选 | dev 清单行数 |
| --- | ---: | ---: | ---: |
| 33 | 15 | 15 | 15 |
| 43 | 167 | 20 | 20 |
| 67 | 80 | 20 | 20 |

## P1 抽点公式和反例

**P1 通过。** 序号 43、67 均实际超过上限。相同的覆盖比较器从摘要绑定的 `dev2915.cbound.json` 逐项取得预期键。两段各自观察 20、期望 20，均逐项同序，两侧重复、遗漏和多余均为 0。保持同序状态、只把上限前数量置为恰好 20 的反例判定为不覆盖，观察与期望相符。[C06][C07][C09][N01]

补充录制数为 0。SSH #5970 只连 243，使用原开发演练 DB 与 A1 程序，CPU `nice -n 19`，返回码 0。台北时间 00:28:03 至 00:28:08，用时约 5 秒。本次运行无需在服务器写文件、解包或删除。未接入真值，未打开留出输入或切分清单。[C06][C08][C10][N01]

## 前提清单与命令范围

| 角色 | 对象 | 支撑范围 |
| --- | --- | --- |
| 前提 | 补充 02 与绑定本次摘要的 PASS 回执，第二阶段交付及把关、CL971 复核 | 授权、原三段、待覆盖的抽点分支。[C01][C02][C03] |
| 前提 | 第二阶段 A1 原入口及网格，243 Task B 源码与配置，补充 05 原成员表 | 原资格、序号、上限前计数和原函数调用 |
| 前提 | dev 正对照 `dev2915.cbound.json`、同一覆盖比较器 | 预期键顺序与两侧对账。[C06][C07] |
| 前提 | SSH #5970 的 `request.txt`、`meta.json`、`stdout.txt`、`stderr.txt` | 实际主机、运行时间、全部观察值和退出码。[C06][C08][C10] |
| 工具 | `check_stage2_cap.py`、`run_stage2_cap_243.sh`、验收计划、SSH 包装器、v6 提交检查 | 实行与复现 |

Codex 手工核对本轮本机命令与 SSH #5970 请求。脚本使用原脚本原字节，附条件的解包分支未触发。操作者输出只含录制序号、计数和对账结果，不含录制名。无服务器写入、文件删除或子代理调用。[C01][C05][C06][C08][N01]

初稿提交检查指出前提清单的对照与 SSH 证据行缺就地标签。已补标签，实测及判据保持原样。初稿回执保存在 `CLAIMS_REPORT_CL965_STAGE2_CAP_CHECK.txt`。[N01]

```claims
C01 | sha | T5\cl965_heldout7b_apply_entry\SUPPLEMENT_02_CL965_STAGE2_CAP_CHECK.md | f306deb5a9a672e53f460b041f9aeb81f81e3cfa99cccdb6be723ea813a89d17
C02 | sha | T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2.md | d2b097ac294cea266d65a52dee5381fd7690fba566c1c77786511f236e07fc29
C03 | output | T5\cl965_heldout7b_apply_entry\CLAIMS_SUPPLEMENT_02_CL965_STAGE2_CAP_CHECK_2.txt | regex ^RESULT: PASS$ | exactly 1
C04 | sha | T5\cl965_heldout7b_apply_entry\exec2\enumerate_recordings_v1.py | 35e213f754dc977eeac5f8536681b22de6b202104e276e996992f7b12fff462c
C05 | sha | T5\cl965_heldout7b_apply_entry\exec2\check_stage2_cap.py | 7707c0c85854a26602b5a0c90f55884ec092fdd04386b7191887478cf2f85cb3
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5970_10.4.42.243\stdout.txt | bbfb82a4dbf7648c4a268c38ce7cb7d0004e35ddf73e12fd8d7ec64c55d229a0
C07 | sha | T5\cl133_dev_to_241_and_783\deploy\inputs\dev2915.cbound.json | 7ac982fa92afaf9b44642db754195a5a588f55d3080c478a6ba029c729e24e9d
C08 | sha | T5\cl965_heldout7b_apply_entry\exec2\run_stage2_cap_243.sh | a963f8fa96e214ba38409a79c7e5e80062eaff04a3558465d3e0687a57e0f2a8
C09 | sha | T5\cl965_heldout7b_apply_entry\exec2\ACCEPTANCE_PLAN_CL965_STAGE2_CAP_CHECK.md | 2cc02e467144578a2b0cc7d8ef64e2a2155311e632a4fdaeffe48e47007adbe5
C10 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5970_10.4.42.243\meta.json | regex ^\s*"rc": 0,$ | exactly 1
N01 | nocode | 本轮实测、工程范围、计划与处置记录
```
