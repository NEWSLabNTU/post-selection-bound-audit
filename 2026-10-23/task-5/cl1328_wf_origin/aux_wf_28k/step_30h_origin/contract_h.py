"""Pure input checks shared between the holder and the admitted worker."""
from pathlib import PurePosixPath
import re,hashlib,json

SOURCES=(('read_set','S3_READ_SET_241.json'),('registry','SOURCE_S3_SHA256_REGISTRY_241.json'))
ROLES=('06','07','08')
SEALS=('N1_a0','N1b_a0','N2_a0','N2_a1')

def need(v,tag='binding'):
    if not v:raise ValueError(tag)
def keys(d,names):
    need(type(d) is dict and set(d)==set(names),'fields')
def pin(s):return type(s) is str and bool(re.fullmatch('[0-9a-f]{64}',s)) and len(set(s))>1
def sha(data):return hashlib.sha256(data).hexdigest()
def encode(value):
    return (json.dumps(value,ensure_ascii=False,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n').encode()

def validate(a,role,owner,build):
    keys(a,'owner role checks gates mode first sources seals build'.split())
    need(role in ROLES and a['role']==role and a['owner']==owner and a['build']==build)
    keys(a['gates'],ROLES)
    for v in a['gates'].values():
        keys(v,('pass','receipt'))
        need(type(v['pass']) is bool and pin(v['receipt']))
    need(a['gates'][role]['pass'] is True,'gate')
    keys(a['checks'],'ordered eligibility construction independent freeze custody resources'.split())
    need(all(pin(h) for h in a['checks'].values()))
    keys(a['seals'],SEALS)
    need(all(pin(h) for h in a['seals'].values()) and len(set(a['seals'].values()))==len(SEALS))
    keys(a['sources'],[k for k,_ in SOURCES])
    for k,leaf in SOURCES:
        v=a['sources'][k]
        keys(v,('path','sha256'))
        p=PurePosixPath(v['path'])
        need(p.is_absolute() and p.root=='/' and p.name==leaf and '..' not in p.parts
             and str(p)==v['path'] and not any(ord(c)<32 for c in str(p)) and pin(v['sha256']))
    need((a['mode']=='LEDGER' and a['first'] is None) or
         (a['mode']=='FIRST' and pin(a['first'])),'exclusive-column')
    return sha(''.join(a['sources'][k]['sha256'] for k,_ in SOURCES).encode())
