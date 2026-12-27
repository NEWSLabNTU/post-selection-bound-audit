"""Independently resolve the chosen physical key, then the S and N6 increments."""
def check(raw,r,a,eq):
    ps,pg,s,g,j,tag,d,m,h,si,gi,ho,xn,ni=a
    eq('key',r['key'],raw['key'])
    ledger=raw['ledger']
    rows=[i for i in range(len(ledger)) if ledger[i][0]=='R']
    eq('best',r['best'],j)
    eq('physical',r['phys'],rows[j])
    eq('action',r['action'],tag)
    eq('registered',ledger[rows[j]][1],tag)
    eq('executed',r['executed'],j if m else -1)
    eq('executed.key',r['actual_key'],tag if m else None)
    # Never index with -1. On closed rows j is the pre-gate winner.
    p=next(v for k,t,v in ledger if k=='P')
    v=next(v for k,t,v in ledger if k=='R' and t==tag)
    eq('reconstructed',v-p,d)
    eq('displacement',r['d'],d)
    u=raw['y']-raw['base']
    gain=abs(u)-abs(u-d)
    eq('S.potential',r['g_s'],gain)
    eq('S.product',int(r['m'])*gain,si)
    eq('S.m',r['m'],m)
    eq('S.x',r['xs'],d if m else 0)
    eq('S.gain',r['s_inc'],si)
    eq('S.after',abs(u)-abs(u-r['xs']),si)
    eq('N6.signed',-raw['n6_correction'],xn)
    eq('N6.product',int(r['ho'])*(abs(u)-abs(u-xn)),ni)
    eq('N6.ho',r['ho'],ho)
    eq('N6.x',r['xn'],xn)
    eq('N6.gain',r['n_inc'],ni)
    eq('N6.after',abs(u)-abs(u-r['xn']),ni)
