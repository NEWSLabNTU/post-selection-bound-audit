"""Local candidate for one in-domain receipt. No file access, authority or dispatch.
Caller must authenticate the unique site, root, grant, real outer exit and closed bytes first.
Only accepts final E9 in-memory bytes, never trajectories, a T1 table or initial ledgers.
"""
from site_custody import pack,parse,token,need,sha,SEEDS
PACKAGE='675fae1a05745577963c82565d634a4daf966d55d3a83017ede4cb7d257c1c55'
PLAN='55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952'
VIEWS=('F0-29','F0-36-weight6')

def tup(x):
    need(type(x) is dict and tuple(x)==('@tuple',) and type(x['@tuple']) is list)
    return tuple(x['@tuple'])

def items(x):
    need(type(x) is dict and tuple(x)==('@pairs',) and type(x['@pairs']) is list)
    return x['@pairs']

def project(blob,closed_bytes,*,closed_sha,attempt,context,group_table):
    need(token(closed_sha)==sha(closed_bytes) and sha(group_table)==PLAN)
    end=parse(closed_bytes)
    need((end['attempt'],end['context'])==(attempt,token(context)))
    need(end['buckets']==20 and end['groups']==107 and end['cpu_ns']>0)
    need(end['exits']=={str(i):0 for i in range(20)} and all(type(x) is int for x in end['exits'].values()))
    need(sha(blob)==token(end['private_sha']))
    q=parse(blob)
    need(pack(q)+b'\n'==blob)
    head=dict(schema='S5-restricted-1',context=context,attempt=attempt,package=PACKAGE,
              scope='E9',training='pending_control',T1=False,V=False)
    need(set(head)|{'rows','summary'}==set(q) and all(q[k]==v for k,v in head.items()))
    plan=[]
    for row in group_table.decode().splitlines()[1:]:
        j,a,k,b=row.split('\t')[2:6]
        plan.append((int(j),a,int(k),int(b)))
    plan.sort(key=lambda g:(g[0] or 20,g[3],g[1],g[2]))
    s=q['summary']
    need(s['release'] is False and s['zero_proven'] is False and s['extremes']=='screen only')
    need(s['scope']=='E9' and s['training']=='pending_control')
    need(s['proof']==dict(oracle_agrees=True,cv_both=True,faults_covered=True))
    rows,passing,tables=map(items,(q['rows'],s['eligibility'],s['table_checks']))
    need(len(rows)==len(passing)==len(tables)==len(plan)==len(set(plan))==107)
    records=[]
    for g,(key,row),(pkey,p),(tkey,t) in zip(plan,rows,passing,tables):
        need(key==pkey==tkey and tup(key)==g and row['passing']==p)
        y=tup(p)
        need(y==tuple(i for i in SEEDS if i in y) and row['views']==6)
        need(row['table_check']==t and t['primary']==dict(group=key,scope='E9',passing=p,
             primary_rows=8*(len(y)+int(len(y)>=2)),training='pending_control'))
        need(tuple(a for a,_ in items(row['retained']))==SEEDS)
        for a,c in items(row['retained']):
            need(c['seed']==a and c['n']==5858 and c['n_eligible']==3247)
            need(set(c['first'])=={'S0','R_swap','H_cv_zero','H_cv'} and {'K1','K2','K7'}<=set(c))
        # An incomplete supplemental projection remains separately visible.
        extra=t.get('supplement',{})
        state=extra.get('status') if type(extra) is dict else None
        if state not in ('complete','incomplete','error','no_passing'):
            state='unverified'
        elif state=='complete' and (not y or extra.get('columns')!=33 or
                                    extra.get('supplement_rows')!=len(y)+int(len(y)>=2)):
            state='unverified'
        records.append((g,y,t['primary']['primary_rows'],state,sha(pack([context,key,row]))))
    cohorts={rec[1] for rec in records}
    joint=len(cohorts)==1 and len(records[0][1])>=2
    need(s['joint_support'] is joint)
    events=[]
    for ev in tup(s['fault_events']):
        target,member,name,pos,neg,module,line=tup(ev)
        need(tup(target)==(0,'P2',4,0) and pos=='control_accepted' and neg=='mutation_rejected')
        need(type(module) is str and module and type(line) is int and line>0)
        events.append((member,name,line,sha(pack([context,ev]))))
    expected={(i,k) for i in SEEDS for k in ('physical','fold','views','sign','arms','native','draw')}
    expected.update(('joint',k) for k in ('pool','failed','report'))
    need(len(events)==24 and {(i,k) for i,k,*_ in events}==expected)
    cv={}
    for key,members in (('joint',SEEDS[:2]),('seed only',SEEDS[:1])):
        d=s['directed_endpoints'][key]
        need(tup(d['passing'])==members and d['rows']==(24 if key=='joint' else 8))
        need(d['W2_fault'] in ('not_separated','rejected'))
        cv[key]=d['W2_fault']
    allowed={(m,v) for m in ([(i,) for i in SEEDS]+([records[0][1]] if joint else [])) for v in VIEWS}
    result=[]
    for k,value in items(s['diagnostics']):
        sub,view=tup(k)
        members=tup(sub)
        need((members,view) in allowed and value['release'] is False)
        allowed.remove((members,view))
        if value.get('unresolved') is True:
            result.append((members,view,'unresolved',value['eligible'],value['positive_amplitude']))
            continue
        need(set(value['anchors'])=={'P1a','P1b','P2'})
        flags=[]
        for name in ('P1a','P1b','P2'):
            a=value['anchors'][name]
            need(a['certified'] is False and len(a['detail'])==19)
            flags.append((name,a['recovered'],a['independent']['recovery'],
                          tuple(x['matched']['decreased'] for x in a['detail'][:3]),
                          a['independent']['decreased'],a['screen']['any_recovery'],
                          tuple(value['issues']['by_anchor'][name])))
        result.append((members,view,'review',flags))
    need(not allowed)
    return dict(attempt=attempt,context=context,package=PACKAGE,closed=closed_sha,
                restricted=end['private_sha'],rows=records,events=events,cv=cv,joint=joint,
                diagnostics=result,zero_proven=False,certified=False,release=False)
