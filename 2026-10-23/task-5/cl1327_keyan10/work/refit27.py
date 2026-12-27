from base27 import *
k=N/'dense'
p=d.parent/'cl1327_dense/refit_xy'
m=json.loads(t(k/'OVERLAY.json'))
r='k6r3/refit19.py'
assert m[r]==h(j(18))==h(U/r)
assert h(p/r)=='0bb0052d5991b0137100177c2dcd852166afe0fc6dc9acf44629cdfba52e325e'
def src(n):return next(a/n for a in (k,Y/'dense',U) if (a/n).exists())
assert not any(m[r] in t(src(n)) for n in m if n.endswith('.py'))
ast.parse(t(p/r),feature_version=(3,10))
put(k/r,(p/r).read_bytes())
m[r]=h(k/r)
assert len(m)==65 and all(h(src(n))==v for n,v in m.items())
put(k/'OVERLAY_r2.json',json.dumps(m,sort_keys=True))
print(h(k/'OVERLAY_r2.json'))
