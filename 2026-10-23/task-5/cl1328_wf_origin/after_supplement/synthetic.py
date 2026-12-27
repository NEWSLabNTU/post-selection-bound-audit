from prepare import route,check_ranks
from headers import compare
from hashlib import sha256

def reject(fn,*a):
    try: fn(*a)
    except ValueError:return
    raise RuntimeError('expected rejection')
def h(x):return sha256(str(x).encode()).hexdigest()
rows=[]
orders={}
for s in (6,7,8):
    z=int(s==6)
    orders[s]=[('N1',0),('N1b',0),('N2',0),('N2',1),('N1',1),('N1b',1),('N1',2),('N1b',2),('N1',3),('N1b',3)]
    for t,i in [('actions',0),('zero_gates',z),('reference',0)]+[('positive',j+1+z) for j in range(10)]:
        rows.append(dict(seed=str(s),segment=t,phase_number=i,rc='0',sealed='True',seal_printed_sha256=h(len(rows))))
pins=[r['seal_printed_sha256'] for r in rows]
plan=route(rows,pins,orders)
reject(route,rows[:-1],pins,orders)
reject(route,rows[:-1]+[dict(rows[-1],phase_number=9)],pins,orders)
for s in (20261006,20261007,20261008):
    b=dict(seed=s,checkpoint_sha256=h(s),formal_sha256=h(s+1),cache_sha256=h(2),code_sha256=h(3),input_window_set_sha256=h(4))
    for p in (2,3):
        r=[dict(positive=x['positive'],zero=x['zero'],reference=x['reference'],actions=x['actions'],
                segment='positive',windows=5858,binding=b,set=dict(method=x['method'],amplitude_index=x['amplitude_index'],
                amplitude_m=x['amplitude_m'],version='R')) for x in plan if x['seed']==s and x['read']==p]
        compare(plan,s,p,b,r)
        reject(compare,plan,s,p,b,r[::-1])
        reject(compare,plan,s,p,b,r[:-1])
        reject(compare,plan,s,p,b,[dict(r[0],zero=h('other'))]+r[1:])
        reject(compare,plan,s,p,b,[dict(r[0],binding=dict(b,formal_sha256=h('other')))]+r[1:])
a=tuple(reversed(range(5858)))
check_ranks(a,a)
reject(check_ranks,tuple(i+1 for i in a),a)
reject(check_ranks,a,tuple(sorted(a)))
reject(check_ranks,a,a[:-1]+(1,))
print('SYNTHETIC ONLY: 6 route groups + 1 aligned rank accepted; 29 negatives rejected')
