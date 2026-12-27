import os
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'code')
for name, a, b in (
    ('wmo_free.py', "    pool = ForwardPool(U.child_configs(cfg, work, 'free'), os.path.join(work, 'child.err'), on_event=on_event)\n",
     "    # GPU only: the ledger was made on this GPU, and 2.5 million forwards on the CPU would take most of a day\n"
     "    pool = ForwardPool(U.child_configs(cfg, work, 'free')[:1], os.path.join(work, 'child.err'), backoff=60.0, on_event=on_event)\n"),
    ('rehearse/batch_effect.py', "        y = np.stack([np.asarray(z['gt'], np.float64)[at[w]] for w in fin]) if len(fin) < 100 else np.asarray(z['gt'], np.float64)[[at[w] for w in fin]]\n",
     "        y = np.asarray(z['gt'], np.float64)[[at[w] for w in fin]]\n")):
    p = os.path.join(B, name)
    s = open(p, encoding='utf-8', newline='').read()
    assert s.count(a) == 1, name
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, b))
