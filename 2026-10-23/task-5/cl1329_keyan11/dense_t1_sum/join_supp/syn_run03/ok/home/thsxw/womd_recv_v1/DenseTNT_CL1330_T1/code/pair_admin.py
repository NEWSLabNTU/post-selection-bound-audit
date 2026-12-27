"""Offline reconciliation. Operator supplies authenticated private administrative receipts only."""
import hashlib,json
from profile13 import ROUTE,A,I,SEEDS,ident,need,pinned,spec,valid
def channel(offers):
    return hashlib.sha256(json.dumps(offers,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def check_public(pair,public):
    need(pair['route']==ROUTE and set(public)==set(pair['plans'])=={A,I})
    need(len(set(pair['plans'].values()))==2 and len(set(pair['pairs'].values()))==3)
    need(set(pair['pairs'])==set(map(str,SEEDS)))
    seen=set()
    for role in (A,I):
        pinned(pair['plans'][role])
        need(set(public[role])==set(pair['pairs']))
        for k,v in public[role].items():
            valid(v,role,spec(pair['pairs'][k],int(k),pair['timeout']))
            for j in (0,64):
                key=v['keys'][j:j+64]
                need(key not in seen)
                seen.add(key)

def reconcile(pair,public,ends,exits,root,journal):
    """Run inside original authorized custody only after the actual wrappers have exited.
    exits are independently pinned original receipts, never inferred from a child marker."""
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    check_public(pair,public)
    need(set(ends)==set(exits)=={A,I})
    common={}
    outer={}
    for r in (A,I):
        item=ends[r]
        x=exits[r]
        need(x['role']==r and x['rc']==0 and x['hold'] is False and x['end_sha']==ident(item))
        need(x['command']==pair['commands'][r] and x['pid']==item['supervisor'])
        pinned(x['command'])
        need(item['pair']==ident(pair) and item['public']==ident(public))
        need(item['child_exit']==0 and item['eof'] is True and item['hold'] is False)
        z=item['result']
        need(z['role']==r and z['plan']==pair['plans'][r])
        pinned(z['result'])
        need(set(z['transport'])==set(z['acks'])==set(pair['pairs']))
        for k,v in z['transport'].items():
            data={n:v[n] for n in ('channel','ack','ciphertext','drive')}
            need(set(v)==set(data)|{'signature'} and len(data['ciphertext'])==2)
            h=channel([public[A][k],public[I][k]])
            need(v['channel']==h and v['ack']==z['acks'][k])
            for p in (v['ack'],v['drive']['digest'],*v['ciphertext']):pinned(p)
            need(9676711982<v['drive']['bytes']<=9700000000 and 3<=v['drive']['bundles']<=768)
            pk=Ed25519PublicKey.from_public_bytes(bytes.fromhex(public[r][k]['keys'][64:]))
            pk.verify(bytes.fromhex(v['signature']),bytes.fromhex(h)+ident(data).encode())
            need(common.setdefault(k,data)==data)
        outer[r]=dict(z,transport=common,rc=0,hold=False,outer_receipt=ident(x))
    a,b=outer[A],outer[I]
    need(a['acks']==b['acks'])
    result=dict(route=ROUTE,transport=common,source_outer=a['outer_receipt'],intake_outer=b['outer_receipt'],
                source_exit=0,intake_exit=0,no_hold=True,acks=a['acks'],source_plan=a['plan'],
                source_close=a['result'],intake_plan=b['plan'],intake_close=b['result'],
                root=root,intake_journal=journal)
    return result,outer
