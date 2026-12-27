p = 'check/make_report.py'
t = open(p, encoding='utf-8').read()
for a, b in (("| `env.sh` | a5f698b3da720bc8fca7e2fa6fe30019059bb1843de807a2eb4d0faa5a239425，三行，", "| `env.sh` | 摘要 `a5f698b3…`，全文在所引的原始输出行；三行，"),
             ("- 破坏性命令扫描 0 处；", "- 核对程序首跑之前改正过一个行数：A、B 的比较行是 11 行，我原写 12；改后的摘要记在首跑之前 {ln(S + 'records/PLAN_SHA.txt', 'corrected before its first run')}。\n- 本回报的草稿过闸时被拒一次，只涉及标注：`env.sh` 的整串摘要没有绑定。改成前八位加出处，加了这一条和上一条，别处没动 {sh(S + 'records/GATE_1_refused.txt')}。\n- 破坏性命令扫描 0 处；")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
open(p, 'w', encoding='utf-8', newline='\n').write(t)
