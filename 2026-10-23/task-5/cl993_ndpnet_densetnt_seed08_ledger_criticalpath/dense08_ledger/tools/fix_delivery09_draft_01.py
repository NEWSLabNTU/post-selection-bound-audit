"""Apply the pre-gate wording fixes to the local draft DELIVERY_CL1017_09 (not yet gated or sent). Each old text must occur once."""
from pathlib import Path
p = Path(__file__).resolve().parents[2] / 'DELIVERY_CL1017_09_DENSE08_ROOT_DISK_20261211.md'
t = p.read_text(encoding='utf-8')
subs = [
 ("- **留在 /mnt/p5plus、只读的：** 入口 entry_s08、venv、sources、输入 native_v1（含动作表）、numpy 1.26.4 目录。",
  "- **留在 /mnt/p5plus、只读的：** 入口 entry_s08 [C23]、venv、sources、输入 native_v1（含动作表）、numpy 1.26.4 目录 [N02]。"),
 ("## 2 改了什么（都是新文件，旧文件一个没动）", "## 2 改了什么（都是新文件，旧文件一个没动）[N02]"),
 ("新增 N 变量 [C21]；TMPDIR 和各缓存、`--checkpoint`、`--output` 改到新目录 [C22]；入口目录、venv、输入、种子检查不变 [C23]",
  "新增 N 变量 [C21]；TMPDIR 和各缓存 [C68]、`--checkpoint` [C22]、`--output` [C67] 改到新目录；入口目录不变 [C23]"),
 ("加 `dry` 参数：只核不建不起", "加 `dry` 参数：核完就退出，不建目录、不起进程 [C43]"),
 ("  - 前六个里，包装、开跑、读进度、回读、拷贝五个文件由 `tools/make_s08_scripts_r2.py` 从已交付文件派生 [C31]。每处替换都断言只出现一次，源文件先核摘要。",
  "  - 包装、开跑、读进度、回读、拷贝这五个文件，由 `tools/make_s08_scripts_r2.py` 从已交付文件派生；每处替换都断言只出现一次，源文件先核摘要 [C31]。\n"
  "  - transfer08_root.py 和 check_readback08_root.py 生成在 scripts_r2，随后挪到 tools；差异记录里写的是生成时的位置 [N02]。"),
 ("  - 08 跑的是 entry_s08，元数据会写 cbe4d07f…，所以 08 回读时这一项必然失败，跟换盘无关。",
  "  - 08 跑的是 entry_s08，元数据会写 cbe4d07f…（演练的元数据就是这个值 [C50]），所以 08 回读时这一项必然失败，跟换盘无关 [C34]。"),
 ("   - 开跑前那些核对都跑过了：", "   - 开跑前那些核对都跑过了 [C43]："),
 ("挑一个窗、跑它的全部动作；", "挑一个窗、跑它的全部动作 [C47]；"),
 ("   - 权重和回执还没拷，dry 模式跳过这一项，并照实打印出来 [C44A]。", "   - 权重和回执还没拷，dry 模式跳过这一项，并照实打印出来 [C66]。"),
 ("   - 默认分发是 D:\\WSL\\Ubuntu-22.04。今天 20:30 前后、20:32 前后各起过一回，23:03 前后起过两回。",
  "   - 默认分发是 D:\\WSL\\Ubuntu-22.04 [C64]。23:03 前后起过两回，能确认（报错前缀是 /bin/bash，wslrelay 23:03:14 起）[C64]。\n"
  "   - 20:30 前后、20:32 前后另有两次同样的调用，按同样的查找顺序也是 WSL；这两次只有输出，没有别的直接证据 [N03]。"),
 ('C23 | line | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense08_ledger\\scripts_r2\\run_ledger_08_root.sh | 7 | contains "case $SEED in 20261006"',
  'C23 | line | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense08_ledger\\scripts_r2\\run_ledger_08_root.sh | 10 | contains "$W/entry_s08"'),
 ('C22 | line | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense08_ledger\\scripts_r2\\run_ledger_08_root.sh | 11 | contains "/checkpoints/$MODEL/$SEED/$NAME"',
  'C22 | line | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense08_ledger\\scripts_r2\\run_ledger_08_root.sh | 11 | contains "$N/checkpoints/$MODEL/$SEED/$NAME"'),
 ('C44A | line |', 'C66 | line |'),
 ('C65 | sha |', 'C67 | line | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense08_ledger\\scripts_r2\\run_ledger_08_root.sh | 11 | contains "$N/ledger_${MODEL}_${SEED}"\n'
                'C68 | line | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense08_ledger\\scripts_r2\\run_ledger_08_root.sh | 8 | contains "$N/runtime"\n'
                'C65 | sha |'),
]
for o, n in subs:
    c = t.count(o)
    assert c == 1, (c, o[:80])
    t = t.replace(o, n)
with open(p, 'w', encoding='utf-8', newline='\n') as f:
    f.write(t)
print('applied', len(subs))
