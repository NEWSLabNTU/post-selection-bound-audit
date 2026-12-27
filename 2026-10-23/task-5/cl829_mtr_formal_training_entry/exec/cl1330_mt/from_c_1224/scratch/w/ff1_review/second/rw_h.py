from rw_common import *
out = R / 'h'; out.mkdir()
body = J(W / 'jointA/aggregate/MTR_F_STATISTICS_PRIVATE.json')
def verdict(name, change):
    b = copy.deepcopy(body); change(b)
    f = out / (name.replace(' ', '_')[:60] + '.json'); f.write_bytes(sink.wire(b))
    c, a, h = check_statistics31.verdict(f)
    print('check |', name, '| exit', c, '| absent', len(a), a[:2], '| held', len(h))
A = lambda b: b['beside_the_tables']
print('--- my earlier inputs')
verdict('unchanged', lambda b: None)
verdict('60 other names removed', lambda b: [g.pop(k) for g in b['gates'].values() for k in list(g) if k not in fields31.KEYS])
verdict('beside the tables only absent KeyError', lambda b: b.update(beside_the_tables={'absent': 'KeyError'}))
verdict('label_in_main n=3 with quantiles', lambda b: b['gates'][str(S7)].update(label_in_main=dict(n=3, mean=.5, median=.41, q25=.33, q75=.52, ci95=[.1, .9])))
verdict('table of 06 stored as 07', lambda b: b['gates'].update({str(S7): b['gates'][str(S6)]}))
verdict('R2 n=0', lambda b: b['gates'][str(S7)].update(R2=dict(n=0)))
print('--- new inputs')
verdict('a cell outside the 19 emptied to {}', lambda b: b['gates'][str(S7)].update(Hcomb={}))
verdict('a cell outside the 19 set to null', lambda b: b['gates'][str(S7)].update(model_minus_CV=None))
verdict('a cell outside the 19 with n and mean only', lambda b: b['gates'][str(S7)].update(E=dict(n=25, mean=1.0)))
verdict('F-C pairs of 07 and joint missing', lambda b: [A(b)['certificate_pairs'].pop(k) for k in (str(S7), 'joint')])
verdict('F-C joint_failure instead of joint', lambda b: A(b)['certificate_pairs'].update(joint_failure='ValueError') or A(b)['certificate_pairs'].pop('joint'))
verdict('item 12a holds one of six cells', lambda b: [A(b)['item_12a'].pop(k) for k in list(A(b)['item_12a'])[1:]])
verdict('native totals of one seed only', lambda b: [A(b)['native_top1'].pop(k) for k in (str(S6), str(S7))])
verdict('native totals null for one seed', lambda b: A(b)['native_top1'].update({str(S6): None}))
verdict('passers empty, results absent', lambda b: A(b).update(passers=[], threshold=None, item_12a=None, native_top1=None))
g = body['gates'][str(S6)]
print('names in table and list equal', set(g) == set(check_statistics31.NAMES), len(check_statistics31.NAMES))
print('--- restore')
def tryit(name, state, read):
    try:
        p = st.restore(state, read, d.index); print('restore |', name, '| accepted; table', p.gate is not None, '| C', p.C is not None, '| failure', p.failure)
    except Exception as e: print('restore |', name, '| refused', type(e).__name__, e)
H = {x: J(W / x / 'receipts.json')['handed'] for x in ('s06', 's06_Cbreaks', 's06_second', 's06_neither', 's06_noseries', 's07', 's08', 's08_four')}
rd = lambda x: lambda arm: (W / x / arm).read_bytes()
def alt(x, **kw):
    z = copy.deepcopy(H[x]); z.update({k: v for k, v in kw.items() if k != 'receipts'}); z['receipts'].update(kw.get('receipts', {})); return z
def less(x, *arms):
    z = copy.deepcopy(H[x]); [z['receipts'].pop(k) for k in arms]; return z
tryit('good', H['s08'], rd('s08'))
tryit('08 said to be 07', alt('s08', seed=S7), rd('s08'))
tryit('another index', alt('s08', index='a' * 64), rd('s08'))
for arm in ('F_product', 'F_statistics', 'C_product'):
    tryit(arm + ' of another run with its own digest', alt('s08', receipts={arm: H['s08_four']['receipts'][arm]}), lambda a, arm=arm: rd('s08_four' if a == arm else 's08')(a))
tryit('C_product digest dropped, C kept', less('s08', 'C_product'), rd('s08'))
tryit('C and C_product digests dropped, failure none', less('s08', 'C_product', 'C'), rd('s08'))
tryit('F_statistics digest dropped', less('s08', 'F_statistics'), rd('s08'))
tryit('second record used', H['s06_second'], rd('s06_second'))
tryit('second record presented as the first', alt('s06_second', receipts={'F_product': H['s06_second']['receipts']['F_product_2']}), lambda a: rd('s06_second')('F_product_2' if a == 'F_product' else a))
tryit('both named, second one is of another run', alt('s06', receipts={'F_product_2': 'b' * 64}), rd('s06'))
tryit('both failed', H['s06_neither'], rd('s06_neither'))
tryit('C failed, and the state also names a sealed C', alt('s06_Cbreaks', receipts={'C': 'c' * 64}), rd('s06_Cbreaks'))
