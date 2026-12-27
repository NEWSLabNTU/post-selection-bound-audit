"""PC reconciliation only. No signing, counter creation, ledger opening, path lookup or retries."""
from hashlib import sha256
import json
def H(x):
    return sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest()
def need(ok):
    if not ok:raise ValueError('unresolved, retain original number')
def reconcile(plan,tickets,records,reader):
    # Input is the pre-authenticated complete PC history for the one owner quota, never a server suffix.
    # Use the existing administrative operator's verified owner source, outside the reader account.
    need(plan['host']=='241' and reader['bound_plan']==H(plan) and reader['run']==plan['run'])
    need(reader['access_count']==1 and reader['parents']==reader['lifetimes']==1)
    need(reader['systems']==[20261006,20261007,20261008] and reader['previous_access_closed'] is True)
    # A missing next ticket is legitimate at a partial close. Unknowns are never retried.
    need(len(tickets)<=2 and len({t['id'] for t in tickets})==len(tickets))
    steps=('pre_directory','directory_created','pre_file','file_written')
    need(len(records)<=4 and (len(records)+1)//2<=len(tickets)<=min(2,1+len(records)//2))
    prev=reader['prelog']
    seq=[]
    for i,e in enumerate(records):
        j=i//2
        t=tickets[j]
        path=plan['leaf']+('/WINDOW_ERRORS_MAIN.npz' if j else '')
        need(t['op']==('mkdir','exclusive')[j] and t['target']==path and t['plan']==H(plan))
        need(t['count']==1 and t['owner_verified'] is True and t['current_on_use'] is True)
        if i in (0,2):need(t['after']==prev and t['issued_before_operation'] is True)
        need(e['run']==plan['run'] and e['ticket']==t['id'] and e['prior']==prev)
        need(e['kind']==steps[i] and e['external_confirmed'] is True)
        if i%2==0:
            need(type(e['sequence']) is int and e['sequence']>(seq[-1] if seq else 0))
            seq.append(e['sequence'])
        else:
            need(e['sequence']==seq[-1] and e['request_mode']==(0o700,0o600)[j])
        if i==3:
            need(e['written']==e['bytes_supplied']>0 and e['write_complete'] is True)
            need(e['file_sync'] is True and e['close_complete'] is True and e['readback'] is False)
            need(e['write_sha256']==reader['serialized_sha256'] and e['written']==reader['serialized_length'])
        prev=H(e)
    # No transition from an incomplete prefix is authorized by this retrospective check.
    return dict(evaluation=1,confirmed_reservations=len(seq),unclosed=len(records)%2,
                complete=len(records)==4,allow_retry=False,allow_open=False)
