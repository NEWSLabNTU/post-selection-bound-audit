"""PC administrative path. Receives only part receipts and their digests."""
import hashlib,json,re,time
def card(data):return hashlib.sha256(json.dumps(data,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def check(ok):
    if not ok:raise ValueError('HOLD')
def forward_meta(a,b,pair,deadline,sample):
    history=[]
    total=0
    for stage in range(3):
        tx,rx=(a,b) if stage==1 else (b,a)
        for seq in range(256):
            rec=tx.receive(8192,deadline)
            check(set(rec)=={'pair','stage','seq','n','sha','end'})
            check(rec['pair']==('public_' if sample else 'sealed_')+pair and rec['seq']==seq and rec['stage']==stage)
            check(type(rec['end']) is bool and type(rec['n']) is int and 0<rec['n']<=66*1048576)
            check(re.fullmatch('[a-f0-9]{64}',rec['sha']))
            total+=rec['n']
            check(total<=(16384 if sample else 9700000000))
            rx.send(rec,8192,deadline)
            got=rx.receive(8192,deadline)
            check(got==card(rec))
            tx.send(got,8192,deadline)
            history.append(rec)
            if rec['end']:break
        else:raise ValueError('HOLD')
    return dict(bundles=len(history),bytes=total,digest=card(history))
