from pathlib import Path
p = Path('make_fill.py'); s = p.read_text(encoding='utf-8')
a = "超过 1 毫米的有 %s 个动作 [C43]。这些大多落在没用的候选上，和第一节问 1 一样 [N04]。' % n(wb['over_1mm'])])"
assert s.count(a) == 1
s = s.replace(a, "超过 1 毫米的有 %s 个动作 [C43]。最大的一个动了 %d 毫米，而那次首选只动了 %.2f 毫米 [C46]。' % (n(wb['over_1mm']), round(1000 * worst['max_xy_m']), worst['scored_mean_mm'])])")
b = "F['WB_LINE'] = '\\n'.join(["
assert s.count(b) == 1
s = s.replace(b, "worst, = [json.loads(x[6:]) for x in lines(W) if x.startswith('WORST ')]\nassert worst['top1_same']\nout('C46', W, r'^WORST .*\"max_xy_m\": 0\\.9136.*\"scored_mean_mm\": 0\\.3286.*\"top1_same\": true')\n" + b)
p.write_bytes(s.encode('utf-8'))
q = Path('build_scoring_r2.py'); t = q.read_text(encoding='utf-8')
a = "    done(c, fill('DRAFT_EVIDENCE_r2.md')"
assert t.count(a) == 1
t = t.replace(a, "    c.out('C41', R / 'score_gates_lookc_readwb_01.txt', r'^WB07 r2 .*\"replacements\": 143158, .*\"top1_changes\": 22, ')\n" + a)
q.write_bytes(t.encode('utf-8'))
