"""Reference enumeration starts at action coordinates. No use of producer functions."""
def enumerate_raw(raw):
    u=raw['y']-raw['base']
    _,scale_s,ts,field_s=raw['S']
    _,scale_g,tg,field_g=raw['G']
    ps=-scale_s*field_s
    pg=-scale_g*field_g
    native=next(v for k,t,v in raw['ledger'] if k=='P')
    distances=[]
    winner=None
    for kind,key,value in raw['ledger']:
        if kind!='R':
            continue
        dx=value-native
        distances.append(abs(pg-dx))
        cost=abs(ps-dx)
        if winner is None or cost<winner[0]:
            winner=(cost,key,dx)
    err=abs(u-pg)
    mn=min(distances)
    q=abs(pg-winner[2])
    A=mn>2*err
    B=q-mn>2*err
    return (tuple(distances),mn,q,q-mn,err,err-abs(u-winner[2]),
            (abs(ps)-winner[0]>ts,abs(pg)>tg),(A,B,A and B)),winner[1],2*abs(ps-pg)

def check(raw,r,details,expected,eq):
    full,winner,cap=enumerate_raw(raw)
    eq('hand',full,expected)
    eq('key',details['key'],raw['key'])
    eq('winner',r['action'],winner)
    eq('distance.order',details['ds'],full[0])
    # Keep the two bounds explicit: a wrong minimum can satisfy both.
    eq('bound.one',details['low']<=details['q'],True)
    eq('bound.two',details['q']-details['low']<=cap,True)
    for pos,name in enumerate(('low','q','gap','e','delta','bits','hits'),1):
        eq(name,details[name],full[pos])

def table(observed,expected,eq):
    eq('scope.names',set(observed),set(expected))
    for scope,values in expected.items():
        eq(scope+'.size',len(observed[scope]),len(values))
        for i,label in enumerate(('N','ordered','q_min','gap','coverage','classes','percentiles')):
            eq(scope+'.'+label,observed[scope][i],values[i])
