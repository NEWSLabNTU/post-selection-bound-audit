from pathlib import Path
p = Path(__file__).with_name('release41.txt')
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
sub("""            need(type(pins) is dict and LEDGER <= set(pins) and all(Path(k).name == k for k in pins), 'pins')
""", """            need(type(pins) is dict and LEDGER <= set(pins) and all(PLAIN.fullmatch(k) for k in pins), 'pins')
            need(('READBACK.json' in pins) == ((s, arm) != NO_READBACK), 'readback')
""")
sub("""LEDGER = {'HEADER.json', 'RUN_IDENTITY.json', 'LEDGER.jsonl'}
""", """LEDGER = {'HEADER.json', 'RUN_IDENTITY.json', 'LEDGER.jsonl'}
NO_READBACK = ('20261007', 'C')                                          # the only ledger without one, as DISCLOSURES says
PLAIN = re.compile('[A-Za-z0-9][A-Za-z0-9._-]*')
""")
sub("""re.fullmatch('[A-Za-z0-9][A-Za-z0-9._-]*', d['run'])""", """PLAIN.fullmatch(d['run'])""")
sub("""    del d['ledgers']['20261007']['C']['pins']['READBACK.json']           # there is none, see DISCLOSURES
""", """    s, arm = NO_READBACK
    del d['ledgers'][s][arm]['pins']['READBACK.json']
""")
sub("""  - the paragraph on the order comparison, the five conditions and the disclosures are word for word those kept here
""", """  - the paragraph on the order comparison, the five conditions and the disclosures are word for word those kept here; every
    ledger but 07 C, which the disclosures name, has the digest of its READBACK.json
""")
p.write_text(t, 'utf-8', newline='\n')
p = Path(__file__).with_name('test_release.py')
t = p.read_text('utf-8')
sub("""    table += [('ledgers/%s/checkpoint_sha256' % s""", """    table += [('ledgers/%s/C/pins/READBACK.json' % s, other, 'readback' if s == '20261007' else 'file_digest')]
    table += [('ledgers/%s/checkpoint_sha256' % s""")
sub("""    free = {('without', ('labels', 'kind')), ('emptied', ('rehearsal', 'args')), ('one key more', ('rehearsal', 'args'))} if title == 'made-up' else {('one key more', ('labels',))}
""", """    free = {('emptied', ('rehearsal', 'args')), ('one key more', ('rehearsal', 'args'))} if title == 'made-up' else {('one key more', ('labels',))}
""")
sub("""sorted(passed), sorted(k for k in free if k != ('without', ('labels', 'kind'))))""", """sorted(passed), sorted(free))""")
p.write_text(t, 'utf-8', newline='\n')
p = Path(__file__).with_name('test_store.py')
t = p.read_text('utf-8')
sub("""check('failed() twice', (word(sink.failed, SEED, 'C_product', 'KeyError'), names(d)[-1], names(d).count('C_product.unsealed')), ('accepted', names(d)[-1], 1))""",
    """check('failed() twice', (word(sink.failed, SEED, 'C_product', 'KeyError'), [x for x in names(d) if x.startswith('C_product')]), ('accepted', ['C_product.unsealed']))""")
p.write_text(t, 'utf-8', newline='\n')
print('done')
