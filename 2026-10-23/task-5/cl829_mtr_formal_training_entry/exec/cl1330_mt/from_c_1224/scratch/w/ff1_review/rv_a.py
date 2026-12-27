from rv_common import *
out = R / 'a'; out.mkdir()
S6, S7, S8 = d.SEEDS
def compare(title, live, folder):
    rest = {S7: stored('s07'), S8: stored('s08')}
    res = {}
    for name, p in (('in memory', live), ('restored', back(S6, live.receipts, folder))):
        rc, root, r, pr = finish({S6: p, **rest}, out / (title + ' ' + name))
        res[name] = {k: d.H((root / v).read_bytes()) for k, v in sink.NAMES.items() if (root / v).exists()}
        print(title, '|', name, '| rc', rc[:2], '| C status', J(root / sink.NAMES['certificate'])['seeds'][str(S6)],
              '| certificate_failed', r.certificate_failed, '| pairs', sorted(map(str, pr)))
    print('   same files:', {k: res['in memory'][k] == res['restored'][k] for k in res['in memory']})
# 1. the C stream itself is wrong after ten windows (a mismatch the program refuses)
def broken(stream):
    for i, x in enumerate(stream):
        if i == 10: raise ValueError('made-up C fault')
        yield x
p, f = stage(S6, out / 's1', cert_change=broken)
print('stage 1', p.failure, p.unrecorded, sorted(p.receipts), f.log)
compare('C fails', p, out / 's1')
# 2. C is read and sealed, only the write of C_product fails
p, f = stage(S6, out / 's2', refuse=['C_product'])
print('stage 2', p.failure, p.unrecorded, sorted(p.receipts), f.log)
compare('C_product lost', p, out / 's2')
