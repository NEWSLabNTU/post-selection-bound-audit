"""Pure input checks shared between the holder and the admitted worker."""
import re,hashlib,json

SCOPE_K='de6a79293f3f1634d5f86fba0830c895df00d1ebcc802978dd4d9b43c19b2286'
ANSWER_K='f4d832f5750652c5aef8a55907a86e127f7196e9f43b97873a782c739eb111b5'
SOURCES='release scope answer unavailable batch leader deadline'.split()
def binding(x):
    keys(x,SOURCES)
    need(x['scope']==SCOPE_K and x['answer']==ANSWER_K and x['leader'] in ROLES)
    need(all(pin(x[k]) for k in ('release','unavailable','batch')))
    need(type(x['deadline']) is int and x['deadline']>0)
    return x['release']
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
    binding(a['sources'])
    need((a['mode']=='LEDGER' and a['first'] is None) or
         (a['mode']=='FIRST' and pin(a['first'])),'exclusive-column')
    return a['sources']['release']
