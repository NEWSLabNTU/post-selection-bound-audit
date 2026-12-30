"""Byte and scheduling contract. All variable terms come from the original owner.
No site probe. Re-evaluate with a same-window grant at admission.
"""
from anchor_n import require, pin

def natural(n,zero=False):
    return type(n) is int and n>=int(not zero)

def floor(a,sizes):
    # Conservative reserve for reader arrays. All three groups retain deltas, the
    # first keeps menu coordinates. Full-seed raw blocks coexist for at most one seed.
    require(tuple(sizes)==tuple(a.FIXED) and all(natural(n) for n in sizes.values()),'sizes')
    block=a.N*a.ROWB
    require(all(sizes[k+'.stream']==block for k in a.SEEDS),'stream-bytes')
    scalar=8
    coords=30*2*scalar
    frames=4*a.N*coords + a.NWIN*(5*coords+3*29*scalar)
    extra=sum(n for k,n in sizes.items() if not k.endswith('.stream'))
    # This term does not estimate Python heap or fitting. Those remain explicit.
    return block+frames+extra

def usable(q,a,sizes,now,scope):
    required={'scope','cpus','active_cpus','available','growth','margin','process_cap',
              'heap_and_stack','fit_and_draws','scratch','quota','free_bytes','inodes','free_inodes',
              'wall_ns','expires_ns','generation','verified'}
    require(type(q) is dict and set(q)==required and q['verified'] is True
            and pin(scope) and q['scope']==scope and pin(q['generation']),'budget-source')
    for k in required-{'scope','cpus','active_cpus','verified','generation'}:
        require(natural(q[k],k=='growth'),'budget-number')
    cpus=q['cpus']
    require(type(cpus) is tuple and cpus and cpus==tuple(sorted(set(cpus))) and
            all(natural(i,True) for i in cpus) and q['active_cpus']==cpus,'affinity')
    require(natural(now) and now+q['wall_ns']<=q['expires_ns'],'budget-time')
    reserve=floor(a,sizes)+q['heap_and_stack']+q['fit_and_draws']
    require(q['process_cap']>=reserve and q['available']>=q['process_cap']+q['growth']+q['margin'],'budget-ram')
    require(min(q['quota'],q['free_bytes'])>=q['scratch'] and q['free_inodes']>=q['inodes'],'budget-disk')
    return True
