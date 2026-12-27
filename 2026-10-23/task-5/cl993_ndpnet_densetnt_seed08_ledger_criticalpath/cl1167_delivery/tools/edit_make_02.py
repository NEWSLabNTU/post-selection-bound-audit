"""After gate refusal 01: the gate takes spaces off the ends of a pattern, my pattern for C24 ended in a space after two optional parts, so it met every PASS line (31, not 2). C24 and C37 now name one case each; out() strips as the gate does."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]; p = H / 'make_delivery.py'; t = p.read_text(encoding='utf-8')
for a, b in (("out('C24', J, r'^PASS (?:21_one_failure_is_tried_again)?(?:23_a_failed_check_is_not_tried_again)? ', 2)", "out('C24', J, r'^PASS 21_one_failure_is_tried_again'), out('C37', J, r'^PASS 23_a_failed_check_is_not_tried_again')"),
             ("def out(tag, rel, rx, n=1):\n", "def out(tag, rel, rx, n=1):\n    rx = rx.strip()   # the gate does the same\n")):
    assert t.count(a) == 1, a[:50]; t = t.replace(a, b)
p.write_bytes(t.encode()); q = H / 'template.md'; b = q.read_text(encoding='utf-8')
for x, y in (('程序自己出错的一片重跑一次 [C24]。', '程序自己出错的一片重跑一次 [C24][C37]。'), ('最后一轮整套重跑，全过 [C22]。', '最后一轮整套重跑，全过 [C22]。\n- 本件第一次过门被拒：C24 的匹配式末尾是空格，门会去掉它，于是匹配到全部 31 行而不是 2 行。我把它拆成 C24、C37 两条，各写明一种情形；正文的事实没有改，被拒的回执留着 [N01]。')):
    assert b.count(x) == 1, x; b = b.replace(x, y)
q.write_bytes(b.encode())
