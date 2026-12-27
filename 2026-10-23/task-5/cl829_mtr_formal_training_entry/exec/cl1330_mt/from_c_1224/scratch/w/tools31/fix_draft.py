from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/make_draft41.py')
t = p.read_text('utf-8')
for a, b in (("o06=T5 / 'cl1330_keyan10/records/primary30_high06.json')", "o06=T5 / 'cl1330_keyan10/records/primary30_high06.json',\n               identity=MT.parent / 'cl1118_inputs/records/COPIES_COMPARED_01.txt', construct=MT / 'order139s08/construct06.py')"),
             ("a['checkpoint_sha256'] = o06['checkpoint']\n",
              "old = {x.split()[1]: dict(zip(x.split()[2::2], x.split()[3::2])) for x in SOURCES['identity'].read_text('utf-8').splitlines() if x.startswith('IDENTITY s0')}\n"
              "for x, tag in ((a, '06'), (b, '07'), (c, '08')):\n    k = old['s%s_formal' % tag]\n    assert k['checkpoint'] in SOURCES['construct'].read_text('utf-8')        # the producer of the new ledgers binds the same one\n"
              "    x['checkpoint_sha256'] = k['checkpoint']\n    d['inputs']['input']['sha256'], d['inputs']['selection']['sha256'] = k['input'], k['selection']\n"
              "    d['tables']['202610' + tag]['origins']['sha256'] = H(SOURCES['origins'])\nassert a['checkpoint_sha256'] == o06['checkpoint'] and len({(k['input'], k['selection']) for k in old.values()}) == 1\n")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
