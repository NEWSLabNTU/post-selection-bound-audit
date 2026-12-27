from pathlib import Path
p = Path(__file__).with_name('compare_live.py')
t = p.read_text(encoding='utf-8')
for a, b in (("            if h['answer'] == 'accept' and x.get('handed'):\n", "            if h['answer'] == 'accept' and x.get('handed') and not any(y['state'] in ('C_failed', 'F_differs') for y in x['holds'][k + 1:]):\n                checked += 1\n"),
             ("table, example = rows(sys.argv[3]), collections.Counter(), {}\n", "table, example, checked = rows(sys.argv[3]), collections.Counter(), {}, 0\n"),
             ("    for k, v in table.most_common():\n        print('  %5d", "    print('accepted, and the folder of the question is the one handed over:', checked)\n    for k, v in table.most_common():\n        print('  %5d")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, encoding='utf-8', newline='\n')
