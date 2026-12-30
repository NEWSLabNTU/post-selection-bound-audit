"""Stage-independent checks on job metadata, registered keys and exit records."""
def keys(spec, shape=(100,32,4)):
    a,b,c=shape
    actions=spec['actions']
    need(len(actions)==a,'window count')
    all_keys=set()
    active=set()
    for w,qs in actions.items():
        need(len(qs)==len(set(qs))==b and all(type(q) is int for q in qs),'actions')
        for q in qs:
            orders=spec['orders']['%s:%d'%(w,q)]
            need(len(orders)==c,'orders')
            for n,perm in enumerate(orders):
                key=(w,q,n)
                all_keys.add(key)
                base=list(range(1,len(perm)+1))
                need(sorted(perm)==base,'permutation')
                if perm!=base:active.add(key)
    need(len(all_keys)==a*b*c and active,'key count')
    return all_keys,active

def coverage(rows,active,all_keys=None):
    seen=set()
    for r in rows:
        k=(r['window'],r['q'],r['order'])
        need(type(k[1]) is int and type(k[2]) is int and k not in seen,'repeated key')
        seen.add(k)
        if all_keys is not None:need(r['informative'] is (k in active),'informative')
    need(seen==(active if all_keys is None else all_keys),'coverage')

def layer_signature(expected,dimensions,queries,previous):
    need(expected>0 and len(dimensions)==expected and queries==64,'layer/query count')
    need(all(len(s)==3 and s[:2]==(1,queries) and s[2]>0 for s in dimensions),'layer dimensions')
    need(previous is None or dimensions==previous,'unaligned decoder axes')
    return dimensions

def outcome(stage,rc,summary,n):
    if stage!='J01':
        need(summary.get('worker_rc')==[0]*n and summary.get('parts')==n,'worker or part failure')
    need(summary.get('labels_read') is False,'scope')
    if stage in ('D01','J01'):
        names=('D1','D2','D3','D4') if stage=='D01' else ('N1','N2','N3','N4')
        rules=summary['rules']
        need(set(rules)==set(names) and all(type(v) is bool for v in rules.values()),'rule fields')
        status=summary['status']
        need((status,rc) in [('pass',0),('fail',3)] and (status=='pass')==all(rules.values()),'verdict')
        return 'criteria_stop' if rc else 'checked'
    need(rc==0 and summary['what']=={'G01':'geometry','F01':'forward'}[stage],'mode/exit')
    return 'checked'

def allowed_parent(expected,stage,receipt):
    need((receipt['stage'],receipt['state'],receipt['rc'])==(stage,'checked',0),'parent state')
    need(receipt['case']==expected,'parent scope')

def budget(free,ram,space,required,owed):
    need(len(owed)==4 and all(type(v) is int and v>=0 for v in owed),'commitments')
    have=(free if free is not None else 0,ram,*space)
    need(len(have)==4 and all(a-b>=c for a,b,c in zip(have,owed,required)),'resources')
