"""Write the hold-script submission for SHA approval (CL539 ruling 1).  Digests are computed; new files only.

usage: make_submission_hold.py WORKFLOW_RESULT
"""
import datetime
import hashlib
import pathlib
import sys

W = pathlib.Path(__file__).resolve().parent.parent
R, S = W / 'records', W / 'resume01'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def F(p):
    return '`%s`（`%s`）' % (p.relative_to(W).as_posix(), sha(p))


copy = R / 'HOLD_REVIEW_WORKFLOW_RESULT.txt'
with open(copy, 'xb') as f:
    f.write(pathlib.Path(sys.argv[1]).read_bytes())
H = S / 's87_hold_review.remote.sh'
ruling = W.parent.parent / 'cl539_rulings_0054' / 'RULING_CL308_W2_SIX_QUESTIONS.md'
DRILL = R / 'HOLD_REVIEW_DRILL_OUTPUT.txt'

doc = f"""# CL539 问题 1：封存前按住的脚本，送审

写前读钟：{datetime.datetime.now():%Y-%m-%d %H:%M}（+08:00）。执行方。依据 `RULING_CL308_W2_SIX_QUESTIONS.md`（`{sha(ruling)}`）。**脚本没有发送过，也没有用过；得到下面这个 SHA 的批准之前不用。**

## 一、请批准

- 脚本：`resume01/s87_hold_review.remote.sh`，SHA-256 **`{sha(H)}`**。
- 只写一个文件：`/home/thsxw/cl131/cl308_womd_noise_w1/work/status/STOP_review_20261008`。路径全是字面量；`set -C`；不发信号、不写 YIELD、不碰别的文件。写完打印 `ls -l` 与摘要。
- 退出码：0 已写；3 状态目录不存在；4 文件已在或建不了；5 封存已开始；6 `stages.log` 读不了；7 已写但显示失败。
- **比你要的多两条拒绝，请一并准或不准：**
  - 5：封存已开始就不写（你第 1 条“不打断，报告”）。
  - 6：读不了 `stages.log`、判断不了封存是否开始时也不写。代价是这时按不住。

## 二、演练与核对

- 本机演练 39 项、不符 0：{F(S / 'drill_hold_review.py')}，{F(DRILL)}。你点名的三例（目录在、目录不在、文件已存在）与另四例，预期写在演练脚本开头；另用部署版 `stage.sh` 第 9 行验过有此文件时以 7 退出、没有时放行。演练只替换字面根路径、用函数代替 `nvidia-smi`，是 Git Bash，不是 241。
- 你第 1 节没核的两点，已在 241 上只读核过，20 项、不符 0：{F(R / 'RULING539_CHECK_OUTPUT.txt')}（取数 {F(R / 'RULING539_STAGE_ENTRY_FETCH_OUTPUT.txt')}）。第二波用的是这份 `stage.sh`；封存是计划第 11 行，经它进入。同一份输出含问题 6 的核对：读的是 `cl436_womd_reader_implementation/code/womdr/release.py`，`receipts.py` 第 401 行从它导入。`code/` 是不是某个冻结的候选版本，未核；若你指的是某个候选版本，那一项算“未核”。
- 两个只读代理攻击了这份脚本，都判“原样送审”：{F(copy)}；代理越界 0：{F(R / 'HOLD_REVIEW_AGENT_SCAN_OUTPUT.txt')}。
- 它们留下未证的几点已核，20 项、不符 0：{F(R / 'HOLD_CLAIMS_CHECK_OUTPUT.txt')}。`admission.py` 与 `sandbox.sh` 不认 STOP、不发信号，YIELD 只因训练与 `/home` 两个理由写；01:02 时 241 上没有 08 的封存开始行、没有此文件、没有 STOP 或 YIELD。

## 三、批准前要知道的后果

1. **封存一开始，验收也就按不住。** 脚本以 5 退出，封存结束后链会自动跑 `accept_20261008`，它不查 STOP，可能写出 `passed: true` 的回执。**请明确“那份封存不验收”的意思。建议：** 指你不验收，该回执作废，脚本不改；若要连验收这一阶段也拦，需要另一份规则与脚本。
2. **它按住的是下一次阶段入口，有一个窄窗口。** 若文件恰在某阶段过了入口、工人还没查 STOP 时落下：正幅与封存会在写任何数据之前以 4 退出，链再写一个 `STOP_<阶段>`。若落在工人查过之后：该阶段跑完，按住的是再下一个。所以只凭 WRITTEN 不说“封存已按住”，用后读阶段日志再报。
3. **按住就是结束这条链。** 链以 7 退出，启动器随之退出，两项守卫也停。删掉或移开文件不会续跑；续跑照问题 2 另审。此文件与任何 `STOP_<阶段>` 怎样移开，也要你点名。
4. **退出码 4、7、连接中断、超时都算“状态不明”。** 文件可能已经建出。只用 {F(S / 's88_hold_state.remote.sh')} 只读确认，不据此报“没写”，也不重发。

## 四、批准后怎样用

只在某个分区核对不符、封存尚未开始时用。在 `wave2` 下只运行这一行：

```
echo "{sha(H)}  resume01/s87_hold_review.remote.sh" | sha256sum -c - && python ssh/run_ssh.py resume01/s87_hold_review.remote.sh --timeout 60
```

同时有 `[ssh_log] … rc=0`、`WRITTEN`、`ls -l` 与摘要两行、`=== end`，才算已写（SSH 包装器自己的退出码不作数）。随后只读读一次状态并报告。

## 五、现状

`pos_20261008_N1_0` 于 01:02:34 以 rc 0 结束，`pos_20261008_N1_1` 于 01:02:35 开始（SSH #1814）。第一个分区的核对随后做；在你批准之前若不符，照裁定只报告。

## 六、规则 12 的扫描

随本次交付：`COMMAND_SCAN_HOLD_OUTPUT.txt`、`COMMAND_SCAN_HOLD_BODIES_OUTPUT.txt`。摘要表：`SHA256SUMS_CL308_W2_HOLD_SUBMISSION.txt`。
"""
out = R / 'SUBMISSION_W2_HOLD_SCRIPT.md'
with open(out, 'xb') as f:
    f.write(doc.encode('utf-8'))
print(out.name, sha(out))
print('hold script', sha(H))
