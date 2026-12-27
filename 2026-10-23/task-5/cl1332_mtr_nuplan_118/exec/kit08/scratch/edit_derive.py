from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'derive_kit.py'
s = p.read_text(encoding='utf-8')
a = """    ("        t = source(folder / (k + '_s07.json'), want)\\n","""
assert s.count(a) == 1
s = s.replace(a, '''    ("        put('remote/%s_%s.sh' % (rd, tag), t.replace(", "        g = '$P/log/checks_gpu0_s07_w2'\\n"
     "        more = ('echo \\"== two-card control\\"; cat %s/chain.log %s/K4_JUDGE.out 2>/dev/null; grep -h \\"^RESULT \\\\\\\\|^CMP \\" %s/*.out %s/cmp/*.out 2>/dev/null | sed \\"s/^/GPU0 /\\"\\\\n' % (g, g, g, g) if rd != 'read_prod' else\\n"
     "                'echo \\"== after production\\"; cat $L/after.log 2>/dev/null; cat $P/full_compare_s07/FULL.out 2>/dev/null | grep -v SELFTEST | cut -c1-1500; cd $P/cause_full_s07 2>/dev/null && cat RUN.log PLAN.out MERGE.out JUDGE_FULL.out 2>/dev/null | cut -c1-500\\\\n')\\n"
     "        t = swap(t, [('echo READ_END', more + 'echo READ_END', 1)], rd)\\n"
     "        put('remote/%s_%s.sh' % (rd, tag), t.replace("),
''' + a)
p.write_bytes(s.encode())
