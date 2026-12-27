from pathlib import Path
H = Path(__file__).resolve().parent
p = H / 'DRAFT_WALK_HELDOUT.md'
s = p.read_text(encoding='utf-8')
a = '数出存储预测完全相同的替换动作；开发集上今天正在数 [N07]|'
assert s.count(a) == 1
s = s.replace(a, '数出首选轨迹完全相同的替换动作。开发集上 06、07 今天都数过，是 0 [C76][C77]；留出账出来后照数 [N07]|')
p.write_bytes(s.encode('utf-8'))
b = H / 'build_walk_heldout.py'
t = b.read_text(encoding='utf-8')
k = "c.line('C75', LOG, '\"partial_excluded\": 0', at=45)\n"
assert t.count(k) == 1
t = t.replace(k, k + "FACTS = E / 'eval_4090_118_20261212/records/score_gates_facts_08.txt'\nc.out('C76', FACTS, r'^TIES 06 .*\"tied_actions\": 0')\nc.out('C77', FACTS, r'^TIES 07 .*\"tied_actions\": 0')\n")
b.write_bytes(t.encode('utf-8'))
