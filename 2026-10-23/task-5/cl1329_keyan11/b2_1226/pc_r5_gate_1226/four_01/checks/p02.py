"""Arm identity, pre-gate fields and scores, actual CG correction (constant-axis mm)."""
def check(raw,r,a,eq):
    ps,pg,s,g,j,tag,d,m,h,si,gi,ho,xn,ni=a
    eq('key',r['key'],raw['key'])
    for name,want in [('S',ps),('G',pg)]:
        eq(name+'.fit',r[name],raw[name])
        alpha,scale,t,f=raw[name]
        eq(name+'.signed',-scale*f,want)
        eq(name+'.field',r['p'+name.lower()],want)
    deltas=[v-raw['ledger'][0][2] for kind,k,v in raw['ledger'] if kind=='R']
    ranks=[abs(ps)-abs(ps-x) for x in deltas]
    eq('S.max',r['s'],max(ranks))
    eq('S.score',r['s'],s)
    eq('S.first',r['best'],ranks.index(s))
    eq('S.tag',r['action'],tag)
    eq('G.score',r['g'],g)
    eq('G.length',r['g'],abs(pg))
    u=raw['y']-raw['base']
    hypothetical=abs(u)-abs(u-pg)
    eq('G.potential',r['g_g'],hypothetical)
    eq('G.product',int(r['h'])*hypothetical,gi)
    eq('G.h',r['h'],h)
    eq('G.x',r['xg'],pg if h else 0)
    eq('G.gain',r['g_inc'],gi)
    eq('G.after',abs(u)-abs(u-r['xg']),gi)
