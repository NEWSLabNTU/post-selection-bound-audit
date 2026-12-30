"""Pure input checks shared between the holder and the admitted worker."""
import re,hashlib,json

SOURCES=('release','projection','order')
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
    keys(a['sources'],SOURCES)
    need(all(pin(a['sources'][k]) for k in SOURCES))
    need((a['mode']=='LEDGER' and a['first'] is None) or
         (a['mode']=='FIRST' and pin(a['first'])),'exclusive-column')
    return a['sources']['release']
