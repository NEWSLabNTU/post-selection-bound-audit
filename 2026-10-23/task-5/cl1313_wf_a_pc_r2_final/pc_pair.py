# Original bridge.check_pair verbatim with PC-safe imports and literal POSIX roots.
import hashlib,json,re
from pathlib import Path
RUN='WF-TABLE-CL1308-a01'
SRC='/tmp3/thsxw_wf/womd_v1/wft_tables_cl1308_a01'
DST='/home/thsxw/WF_TRAIN_CL1312_a01/six'
PIN='46d8b53b176955e3bcaca47dcc994454d34125cbee4ca342349dd4b156f60099'
def need(x):
    if not x:raise ValueError('HOLD')
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def valid(h):return isinstance(h,str) and re.fullmatch('[a-f0-9]{64}',h) and len(set(h))>1
def bindings():
    b=(Path(__file__).parent/'link'/'cl1312_wf_restricted_handoff'/'BINDINGS.json').read_bytes()
    need(sha(b)==PIN)
    return json.loads(b)

def check_pair(receipts):
    '''Administrative evidence only. Parent authenticates each original before this call.'''
    need(set(receipts)=={'export','receive'})
    for role,row in receipts.items():
        scope=json.loads(row['scope'])
        claim=json.loads(row['claim'])
        done=json.loads(row['done'])
        ticket=claim['ticket']
        need(scope==claim['scope'] and ticket['scope_sha']==sha(wire(scope)))
        need(scope['role']==scope['unit']==role and scope['purpose']=='custody_only')
        need(scope['run']==RUN and scope['binding']==PIN and scope['seed'] is None)
        need(scope['src']==str(SRC) and scope['dst']==str(DST))
        need(done==dict(unit=role,claim=sha(row['claim']),bindings=PIN,files=bindings()['files']))
        need(row['pid']==scope['pid'] and row['exit_observed'] is True)
        for key in ('process_rc','shell_rc','transport_rc'):
            need(type(row[key]) is int and row[key]==0)
        need(row['done_sha256']==sha(row['done']) and row['complete'] is True)
        need(ticket['evidence']['owner_transfer']==row['owner_transfer'])
    a,b=receipts['export'],receipts['receive']
    need(a['owner_transfer']==b['owner_transfer'] and a['channel']==b['channel'] and valid(a['channel']))

