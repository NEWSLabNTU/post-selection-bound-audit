"""Attach editorial dispositions to the saved A3 occurrences and sum them, without re-gating."""
from collections import Counter
from pathlib import Path
import json

here = Path(__file__).resolve().parents[1]
records = here/"records"
rows = json.loads((records/"a3_rows.json").read_text(encoding="utf-8"))
# Occurrences on a source line are listed in gate order. The prose and justification
# are retained alongside the counted category so the reviewer can change the judgment.
decisions = {
 "C18": {
  3:[("改写","条件句涉及将来的裁定，重述恢复条件。")],
  11:[("改写","现有台账是转述，先说明说话者和来源。"),("ruling","原文已有引号，现有 C44 回显同句。")],
  13:[("改写","现为间接引语，可补 C44 所载原话再绑 ruling。")],
  31:[("nonvalue","违反数不为零是处置条件。")],
  32:[("value","分位点参数，可绑设计中的 80%。")],
  35:[("nonvalue","定义推得的恒等式。"),("nonvalue","陈述非零的可能性。")],
  46:[("value","名义覆盖率参数。")],
  52:[("nonvalue","裸节号 11.15。")],
  61:[("value","名义覆盖率参数。"),("nonvalue","裸节号 11.15。")],
  89:[("改写","将来请求授权的条件。")],
  93:[("nonvalue","裸节号 4.2。")],
  94:[("nonvalue","登记的验收条件，尚非实际计数。")],
  95:[("nonvalue","分母为零是定义域条件。")],
  110:[("value","披露实测份额、贡献与区间，原始报告及计算口径须逐量对应。"),("value","原报告有点值、上下端。")],
  114:[("改写","对既有决定的转述；可用 C44 的原话重写。")]},
 "C19":{3:[("改写","等待未来的冻结裁定。")],19:[("value","名义覆盖率参数。")],
        20:[("改写","将来的授权条件。")],31:[("ruling","引文已在 C11 回显行中。")]},
 "C20":{
  3:[("改写","说明推送前的改正流程。")],
  13:[("nonvalue","逐字引述被勘误的旧点值，保留原件 line。"),("value","实测未舍入的点值与端点。"),("value","修正后点值与端点可绑原报告。")],
  14:[("nonvalue","引述待改的旧区间，保留原件 line。"),("value","原报告上下端。"),
      ("nonvalue","被批评的旧值，用其说明取整错误。"),("value","修正后的外向端点。"),("value","已核实的份额、点值。")],
  15:[("改写","引述旧稿中的错误归属。"),("ruling","C16 的同一行含两段引文。"),("改写","区分统筹的建议与负责人的裁定。"),("改写","间接引语；可改用 C16 的原话。")],
  17:[("改写","引用旧稿所写的确认。"),("ruling","C18 的原行含‘冻结’。"),("改写","勘误者描述误归属。"),("改写","转述与审查方的解释混在同句。")],
  21:[("改写","说明勘误类型。")],25:[("改写","推送待负责人决定。")]},
 "C21":{5:[("改写","标题。")],11:[("改写","审查方提出的问题。")],15:[("改写","审查方的确认请求。")]},
 "C22":{5:[("改写","标题。")],11:[("改写","两段引语的说话者不同，需分别标明。")],24:[("改写","描述裁定未涵盖的事项。")]}
}
seen = Counter()
sums = {}
with (records/"a3_dispositions.tsv").open("x",encoding="utf-8") as out:
    print("corpus\trule\toriginal_line\tdisposition\tbasis\tsentence",file=out)
    for cid,rule,n,s in rows:
        k = (cid,n)
        disposition,reason = decisions[cid][n][seen[k]]
        seen[k] += 1
        sums.setdefault(cid,Counter()).update([rule,disposition])
        print(cid,rule,n,disposition,reason,s,sep="\t",file=out)
for cid, by_line in decisions.items():
    for n, options in by_line.items():
        assert seen[cid,n] == len(options)
columns = ("P2","P3","P4","value","ruling","nonvalue","改写")
print("file",*columns,sep="\t")
for cid, counts in sums.items():
    print(cid,*(counts[k] for k in columns),sep="\t")
total = sum(sums.values(),Counter())
print("TOTAL",*(total[k] for k in columns),sep="\t")
print("Observed occurrences",len(rows),"expected all saved A3 occurrences classified")

