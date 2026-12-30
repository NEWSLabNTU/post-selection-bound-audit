"""PC custodian. Run only under the existing private lock. Never emits an approval.
Inputs are separately authenticated dispatch instructions, not a serialized live
control, member, admin buffer, signature key, witness or observation.
The original authorizer must specifically clear these inputs for the wrapper log."""
import sys,json,time,re,types,base64
from pathlib import Path
from hashlib import sha256
HERE=Path(__file__).resolve().parent
D=HERE.parents[5]
T=D.parents[18]
ROOT=T/'cl_mainline_coord_resume_20261226/takeover'
JOIN='14fce1e8ce55bbf9e51a1e8b168b498b69822987b9ac26b1894d3501a9cfddc1'
WRAP='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
PREFIX=['NDP_CONTROL_ONCE','P12_ND_29Q08','P12_ND_29Q_AUDIT08','1','241','172800']
HOST='10.4.42.241'
SECTIONS={'holder':{'index','epoch','listed','CP','pair'},
          'review':{'approved_fields','issuer_pin','trust','grant_cap','unit','rows','extra'},
          'desk':{'grant_bytes','terms','quote','valid_from_ns','valid_until_ns','observer','paths',
                  'floor_bytes','floor_nodes'}}
def need(v):
    if not v:raise ValueError('hold')
def h(b):return sha256(b).hexdigest()
def unique(items):
    d=dict(items)
    need(len(items)==len(d))
    return d
def parse(b):return json.loads(b,object_pairs_hook=unique)
def get(p,pin=None):
    need(p.resolve(strict=True)==p and p.is_file() and p.stat().st_nlink==1)
    raw=p.read_bytes()
    need(pin is None or h(raw)==pin)
    return raw
def decode(blobs):
    need(set(blobs)==set(SECTIONS))
    fields={}
    for k,v in SECTIONS.items():
        part=parse(blobs[k])
        need(type(part) is dict and set(part)==v and not set(part)&set(fields))
        fields.update(part)
    return fields
def index(i):
    need(i==dict(cell='NDPNet',purpose='control-supervise',attempt=PREFIX[1],domain=PREFIX[2],sequence=1)
         and type(i['sequence']) is int)
def header(fields):
    index(fields['index'])
    need(type(fields['epoch']) is str and fields['epoch'] and fields['listed']['epoch']==fields['epoch'])
    return fields
def bridge():
    p=HERE/'join08i.py'
    m=types.ModuleType('nd_custody')
    m.__file__=str(p)
    exec(compile(get(p,JOIN),str(p),'exec',dont_inherit=True),vars(m))
    return m
def pair(md,ack):
    lines=ack.decode('utf-8-sig').splitlines()
    need(lines[0].startswith('commit_gate v6 on ') and lines[-1]=='RESULT: PASS'
         and lines[1]=='draft sha256 after fill: '+h(md))
