# CL539 问题 1：封存前按住的脚本，送审

写前读钟：2026-11-23 01:04（+08:00）。执行方。依据 `RULING_CL308_W2_SIX_QUESTIONS.md`（`1c4960409dbd322ec7aed10aeb4f56f1f970b4d4271526d37636d48b947dd2ec`）。**脚本没有发送过，也没有用过；得到下面这个 SHA 的批准之前不用。**

## 一、请批准

- 脚本：`resume01/s87_hold_review.remote.sh`，SHA-256 **`6919e224c932df0c77a47759b0da20ddae7d331591dc8db2e235815114bf786f`**。
- 只写一个文件：`/home/thsxw/cl131/cl308_womd_noise_w1/work/status/STOP_review_20261008`。路径全是字面量；`set -C`；不发信号、不写 YIELD、不碰别的文件。写完打印 `ls -l` 与摘要。
- 退出码：0 已写；3 状态目录不存在；4 文件已在或建不了；5 封存已开始；6 `stages.log` 读不了；7 已写但显示失败。
- **比你要的多两条拒绝，请一并准或不准：**
  - 5：封存已开始就不写（你第 1 条“不打断，报告”）。
  - 6：读不了 `stages.log`、判断不了封存是否开始时也不写。代价是这时按不住。

## 二、演练与核对

- 本机演练 39 项、不符 0：`resume01/drill_hold_review.py`（`f0114ee0a4304d8bf3e21f08aa1f22f83260d123814295aa799c2c9e636cc97f`），`records/HOLD_REVIEW_DRILL_OUTPUT.txt`（`eba9e3dc994678779fcfea0c4c6401e5a5e40b45e8933875205946edef3d2562`）。你点名的三例（目录在、目录不在、文件已存在）与另四例，预期写在演练脚本开头；另用部署版 `stage.sh` 第 9 行验过有此文件时以 7 退出、没有时放行。演练只替换字面根路径、用函数代替 `nvidia-smi`，是 Git Bash，不是 241。
- 你第 1 节没核的两点，已在 241 上只读核过，20 项、不符 0：`records/RULING539_CHECK_OUTPUT.txt`（`fef6a81d90ba7c3451eeb3c86c4ff9cf9733bda7a7e43d346bc58367484fb56d`）（取数 `records/RULING539_STAGE_ENTRY_FETCH_OUTPUT.txt`（`70c12e90eb22ee995444ad59a7198dffe787cdb2d12b2079a97b5776b3a31bcd`））。第二波用的是这份 `stage.sh`；封存是计划第 11 行，经它进入。同一份输出含问题 6 的核对：读的是 `cl436_womd_reader_implementation/code/womdr/release.py`，`receipts.py` 第 401 行从它导入。`code/` 是不是某个冻结的候选版本，未核；若你指的是某个候选版本，那一项算“未核”。
- 两个只读代理攻击了这份脚本，都判“原样送审”：`records/HOLD_REVIEW_WORKFLOW_RESULT.txt`（`1f6a0b81f0066b99ec1d528cffb4ac9f265fa28f67927966eb92ea964f5eef2f`）；代理越界 0：`records/HOLD_REVIEW_AGENT_SCAN_OUTPUT.txt`（`8c5f9858b8049614f00c71a9ca7fa7a255beb965c29781f9f661b4cf79c82b56`）。
- 它们留下未证的几点已核，20 项、不符 0：`records/HOLD_CLAIMS_CHECK_OUTPUT.txt`（`2bd55aab824d1d2312fb7c922236a80469488da49681cda0f54f73aa8c2787f1`）。`admission.py` 与 `sandbox.sh` 不认 STOP、不发信号，YIELD 只因训练与 `/home` 两个理由写；01:02 时 241 上没有 08 的封存开始行、没有此文件、没有 STOP 或 YIELD。
- 说明 02 B 节第三例：本文的生成脚本第一次因编码解析报错，rc 1，未写任何文件：`records/SUBMISSION_HOLD_MAKE_OUTPUT.txt`（`ff5fa307a56c1e0e84b291be8494a6c05ab7d50875298ad2e8d7bb19bdf450ae`）；诊断 `records/SUBMISSION_HOLD_MAKE_DIAG_OUTPUT.txt`（`35277377bc54b31a100f33fd1c71a5a41215c2e9d813d5a7916f112026366634`）；修正与只再跑一次的输出 `SUBMISSION_HOLD_MAKE_RERUN_OUTPUT.txt`。

## 三、批准前要知道的后果

1. **封存一开始，验收也就按不住。** 脚本以 5 退出，封存结束后链会自动跑 `accept_20261008`，它不查 STOP，可能写出 `passed: true` 的回执。**请明确“那份封存不验收”的意思。建议：** 指你不验收，该回执作废，脚本不改；若要连验收这一阶段也拦，需要另一份规则与脚本。
2. **它按住的是下一次阶段入口，有一个窄窗口。** 若文件恰在某阶段过了入口、工人还没查 STOP 时落下：正幅与封存会在写任何数据之前以 4 退出，链再写一个 `STOP_<阶段>`。若落在工人查过之后：该阶段跑完，按住的是再下一个。所以只凭 WRITTEN 不说“封存已按住”，用后读阶段日志再报。
3. **按住就是结束这条链。** 链以 7 退出，启动器随之退出，两项守卫也停。删掉或移开文件不会续跑；续跑照问题 2 另审。此文件与任何 `STOP_<阶段>` 怎样移开，也要你点名。
4. **退出码 4、7、连接中断、超时都算“状态不明”。** 文件可能已经建出。只用 `resume01/s88_hold_state.remote.sh`（`2ebd72ab562ecb3e5e8bc26c8297fe41dc3f97c8f61fdc0d329214d5b4fb81c4`） 只读确认，不据此报“没写”，也不重发。

## 四、批准后怎样用

只在某个分区核对不符、封存尚未开始时用。在 `wave2` 下只运行这一行：

```
echo "6919e224c932df0c77a47759b0da20ddae7d331591dc8db2e235815114bf786f  resume01/s87_hold_review.remote.sh" | sha256sum -c - && python ssh/run_ssh.py resume01/s87_hold_review.remote.sh --timeout 60
```

同时有 `[ssh_log] … rc=0`、`WRITTEN`、`ls -l` 与摘要两行、`=== end`，才算已写（SSH 包装器自己的退出码不作数）。随后只读读一次状态并报告。

## 五、现状

`pos_20261008_N1_0` 于 01:02:34 以 rc 0 结束，`pos_20261008_N1_1` 于 01:02:35 开始（SSH #1814）。第一个分区的核对随后做；在你批准之前若不符，照裁定只报告。

## 六、规则 12 的扫描

随本次交付：`COMMAND_SCAN_HOLD_OUTPUT.txt`、`COMMAND_SCAN_HOLD_BODIES_OUTPUT.txt`。摘要表：`SHA256SUMS_CL308_W2_HOLD_SUBMISSION.txt`。
