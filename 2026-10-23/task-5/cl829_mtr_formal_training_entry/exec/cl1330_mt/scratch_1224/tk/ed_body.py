from pathlib import Path
p = Path('scratch_1224/cand/body_two_kept.md'); t = p.read_text('utf-8')
R = [("@@FILES@@\n\n", ""),
     ("1. **`F_gain`、`F_pick`、`F_decision` 不影响收不收。** 登记页和放行件里写着验收退出码“0 是全收” {{L release41.py | 退出码 0 是全收}}。以后 0 只说登记要的那些齐了；这三份缺了或坏了，验收另写一行，退出码不变。建议更正件写明。",
      "1. **`F_gain`、`F_pick` 不影响收不收，`F_decision` 缺了也不影响。** 登记页和放行件里写着验收退出码“0 是全收” {{L release41.py | 退出码 0 是全收}}。以后 0 只说登记要的那些齐了；那两份缺了或坏了、`F_decision` 缺了，验收另写一行，退出码不变 {{L check_records42.py | beside everything: they refuse nothing}}。`F_decision` 在而不对，照旧拒收。建议更正件写明。"),
     ("2. **`F_decision` 的一处行为也变了。** 整段重算以后，如果只有这三份与先前封存的不同，不再停下来等负责人，记下名字接着走。原来 `F_decision` 不同会停，可能为一份不进表的记录丢掉 C。",
      "2. **`F_decision` 的那一处放宽，要裁一句**（第四节）。留着就写进更正件：整段重算以后，如果只有这三份与先前封存的不同，不停下来等负责人，记下名字接着走。不留就退回，清单摘要会再变一次。")]
for a, b in R:
    assert t.count(a) == 1, (t.count(a), a[:60])
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
