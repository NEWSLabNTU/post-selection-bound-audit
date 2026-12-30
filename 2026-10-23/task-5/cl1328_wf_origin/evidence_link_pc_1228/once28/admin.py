"""Return only status of the original records. Never attest an unobserved running version."""
MODE='IDENTITY'
def optional(fn,*args):
    try:return fn(*args)
    except Missing:return None

def collect(reader):
    reg=optional(installation,reader)
    sc=optional(scope_record,reader,reg)
    op=optional(owner_record,reader)
    chain=optional(prior,reader,reg,sc)
    five={} if chain is None else all_steps(reader,chain,True)
    def mark(v):return 'LINKED' if v else 'MISSING'
    rows=[]
    for i in (1,2,3):
        c=five.get(i)
        rows.append(dict(install=mark(reg),scope=mark(sc),operator=mark(op),
            handler_relation=mark(reg and sc),receiver_pin='RECORDED' if sc else 'MISSING',
            parent_wait=mark(chain),plan_registration=mark(reg and chain),
            five_steps=mark(len(five)==5),seed_commit=mark(c),
            recorded_members=[mark(c and f in c['files']) for f in MEMBERS],
            loaded_receiver='UNPROVEN',independent_history='UNPROVEN',
            present_files='NOT_CHECKED',overall='UNPROVEN'))
    return rows

def validate(rows):
    need(type(rows) is list and len(rows)==3)
    names='install scope operator handler_relation receiver_pin parent_wait plan_registration five_steps seed_commit recorded_members loaded_receiver independent_history present_files overall'
    status=('MISSING','LINKED')
    for r in rows:
        limited_dict(r,names)
        need(r['receiver_pin'] in ('RECORDED','MISSING'))
        need((r['scope']=='LINKED')==(r['receiver_pin']=='RECORDED'))
        for k in ('loaded_receiver','independent_history','overall'):need(r[k]=='UNPROVEN')
        need(r['present_files']=='NOT_CHECKED')
        mem=r['recorded_members']
        need(type(mem) is list and len(mem)==3 and all(x in status for x in mem))
        for k in ('install','scope','operator','handler_relation','parent_wait','plan_registration','five_steps','seed_commit'):
            need(r[k] in status)
        need((r['handler_relation']=='LINKED')==(r['install']==r['scope']=='LINKED'))
        need((r['plan_registration']=='LINKED')==(r['install']==r['parent_wait']=='LINKED'))
        if r['seed_commit']=='MISSING':need(mem==['MISSING']*3 and r['five_steps']=='MISSING')
        else:need(r['parent_wait']=='LINKED')
    for k in names.split():
        if k not in ('seed_commit','recorded_members'):need(rows[0][k]==rows[1][k]==rows[2][k])
    return True
