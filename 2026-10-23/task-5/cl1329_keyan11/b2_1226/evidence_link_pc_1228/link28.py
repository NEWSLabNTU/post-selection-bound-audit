"""Local verifier for two providers. No I/O. No acquisition or implicit authority.
The trusted archive loader supplies prior pins, signed projections, stat snapshots
and approved pure codecs. Unknown, self-issued or mixed sources must never be passed.
Only a custodian may use the returned objects, in the original domain.
"""
import hashlib
import json
import re
import stat
from dataclasses import dataclass

SEEDS = (20261006, 20261007, 20261008)
ATTEMPT = 'NDPNet-CL1330-T1-a01'
MAIN = 'cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py'
AB_NAMES = ('SEED_AGGREGATES.json','ARM_GAINS.csv','window_quantities.csv')
AB_INDEX = '1ded0fdfb46d7a97b904448859d48045d5f26a5fd2d59e2f5e963d28ce2fcfc1'
BINDER = 'a4b21e4be3baf5da7cf6de9cc6f429d89649d498b08190eccd8005db58c4627a'
READER = 'bda06337ac494eb15a91ac16c0151ddd5f5974cc058bdc8e159d6d2bc6ef1dd2'
P01 = '4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952'
KIT = 'ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6'
WRITER = '267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e'
KIT_MEMBERS = {
    'entry37.py': '280a2ccec76f71aad25d3ca86fccba68759261c29819193a5221246d283f3ce1',
    't1_run.py': 'f7dc4997500222aeab05f7dd12fa00f9a0d4e3e4b4fac815f02d54ae7e462806',
    't1_site.py': '5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b',
    'accept30.py': 'dceb60852eff04090313f82cbc21ce4b03e1e8c0246a77d2e8f2f115f630f65d',
    'seal37.py': 'c96bcfd6f0475c7cdc9a0cd0db8c1addd3d49eb55955de2ee3166659150ce01a',
    't1_outer.py': '6606e5bc1412be38597699aca1f451be346485fd6963727d6aadafe546572602',
    'bind_pc.py': '656282b4a54898755ad4ae7669e6a9fb31a3d1be3ce5f31c4158809db735e834',
    'env_link_pc.py': 'e281b54a525a8661be2e8cc873efb107e27e4ec65f0be8f3736cfc14ac0e8b04',
}
EXT = {'source','clearance','positive_control','fixed_decision_sha256','inventory_review_sha256'}

class Gap(ValueError):
    pass

def need(ok, code):
    if not ok:
        raise Gap(code)

def sha(b):
    need(type(b) is bytes and len(b)>0,'bytes')
    return hashlib.sha256(b).hexdigest()

def pin(h):
    need(type(h) is str and re.fullmatch('[a-f0-9]{64}',h) and h!='0'*64,'pin')
    return h

def wire(x):
    return json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False).encode()

def yes_pin(a,b,tag):
    need(pin(a)==pin(b),tag)

def checked(fn):
    def run(*a,**kw):
        try:
            return fn(*a,**kw)
        except Gap:
            raise
        except Exception:
            pass
        raise Gap('incomplete')
    return run

def json_obj(b):
    def unique(pairs):
        d=dict(pairs)
        need(len(d)==len(pairs),'duplicate')
        return d
    obj=json.loads(b.decode('utf-8-sig'),object_pairs_hook=unique,
                   parse_constant=lambda _:need(False,'number'))
    need(type(obj) is dict,'object')
    return obj

@dataclass(frozen=True,repr=False)
class Journal:
    raw: bytes
    file_stat: tuple    # (lstat mode, owner, nlink)
    done_stat: tuple    # (lstat mode, owner), adjacent directory

@dataclass(frozen=True,repr=False)
class Release:
    package: str
    kit: str
    reader: str
    writer: str
    members: dict
    length: int
    reader_size: int

FORMAL=Release(P01,KIT,READER,WRITER,KIT_MEMBERS,5858,65)

def stages():
    return ('begin',)+tuple(k+str(s) for s in SEEDS for k in ('reserve-','accepted-','closed-'))

def _journal(ref,raw,root,uid,config_pin,s,release):
    """Archive must have independently bound prefix, tail bridge, commit and exit.
    Never take primary/supplement bytes or parse result/log files."""
    seq=stages()
    need(type(uid) is int and uid>0 and root==(stat.S_IFDIR|0o700,uid),'journal-root')
    need(tuple(raw)==seq+('complete',),'stage-list')
    head=pin(ref['session'])
    history=[]
    def step(label,prev,body):
        row=raw[label]
        need(row.file_stat==(stat.S_IFREG|0o600,uid,1) and
             row.done_stat==(stat.S_IFDIR|0o700,uid),'commit-mode')
        doc=dict(attempt=ATTEMPT,session=ref['session'],previous=prev,stage=label,body=body)
        need(row.raw==wire(doc),'wire')
        return sha(row.raw)
    tables=ref['tables29']
    pid=tables['pid']
    need(type(pid) is int and pid>0 and type(tables['module_id']) is int and
         tables['module_id']>0 and set(tables)=={'pid','module_id','file_sha256'},'worker')
    pin(tables['file_sha256'])
    head=step('begin',head,dict(pin=config_pin,mode='formal',package=release.package,
              kit=release.kit,cpus=s['cpus'],tables29=tables,inventory=s['numeric_inventory_sha256']))
    need(tuple(ref['accepted'])==SEEDS,'receipt-roster')
    for seed in SEEDS:
        head=step('reserve-'+str(seed),head,dict(seed=seed,truth='formal',pid=pid))
        label='accepted-'+str(seed)
        token=pin(json_obj(raw[label].raw)['body']['private'])
        head=step(label,head,dict(seed=seed,private=token))
        yes_pin(head,ref['accepted'][seed],'receipt')
        accepted=head
        head=step('closed-'+str(seed),head,dict(seed=seed))
        history.append((seed,accepted,token,head))
    bridge=ref['bridge']  # independently certified binding across omitted stages
    yes_pin(head,bridge['from'],'prefix')
    need(bridge['session']==ref['session'] and bridge['through'] in
         (('primary',),('primary','supplement')),'bridge')
    tail=pin(bridge['to'])
    need(tail!=head,'tail')
    hand=bridge['handoff']
    need(set(hand)=={'primary','supplement'} and hand['primary']=='accepted' and
         type(hand['supplement']) is str and hand['supplement'],'handoff')
    end=step('complete',tail,dict(stages=list(seq+bridge['through']),handoff=hand))
    yes_pin(end,ref['complete'],'complete')
    return tuple(history)

@checked
def ndp(ref,archive,tools,api):
    return _ndp(ref,archive,tools,api,FORMAL)

def _ndp(ref,a,t,api,v):
    # 'ref' is prior, never generated from a. 't' comes from the vetted loader.
    yes_pin(sha(a['session']),ref['session'],'session')
    s=json_obj(a['session'])
    need(s['attempt']==ATTEMPT and s['mode']=='formal' and s['absent']==s['fake']==[],'attempt')
    yes_pin(s['release_sha256'],ref['release'],'release')
    for k,h in (('kit',v.kit),('package',v.package)):
        yes_pin(s[k+'_sha256'],h,k)
        yes_pin(a['deployment'][k],h,'deployment')
    # Authenticated historical deployment must also tie this execution to the reader.
    d=a['deployment']
    yes_pin(d['session'],ref['session'],'installed-session')
    yes_pin(d['release'],ref['release'],'installed-release')
    need(all(d['members'].get(k)==h for k,h in v.members.items()),'kit-member')
    need(set(s['external'])==EXT,'external')
    cfg=a['config']
    need(cfg['model']=='NDPNet' and cfg['scope']=='T1' and cfg['review_only'] is False and
         cfg['training_status']=={str(x):'available' for x in SEEDS},'configuration')
    for k,h in dict(s['external'],numeric_inventory_sha256=s['numeric_inventory_sha256']).items():
        yes_pin(cfg[k],h,'configuration-link')
    code=cfg['code']
    need(len(code)==v.reader_size and code[MAIN]==v.writer,'writer')
    reader=sha(json.dumps(code,sort_keys=True,separators=(',',':')).encode()+b'\n')
    yes_pin(reader,v.reader,'reader-map')
    yes_pin(d['reader'],reader,'deployed-reader')
    yes_pin(d['writer'],v.writer,'deployed-main')
    yes_pin(t['writer_sha'],v.writer,'identity-codec')
    yes_pin(t['binder_sha'],BINDER,'binder')
    config_pin=pin(t['identity'](cfg))
    yes_pin(config_pin,ref['config_pin'],'config-pin')
    pid=ref['tables29']['pid']
    need(code.get(MAIN.rsplit('/',1)[0]+'/tables29.py')==ref['tables29']['file_sha256']
         or [h for k,h in code.items() if k.endswith('/tables29.py')]==[ref['tables29']['file_sha256']],
         'tables29')
    records=_journal(ref,a['journal'],a['root_stat'],ref['uid'],config_pin,s,v)
    yes_pin(sha(a['exit']),ref['exit'],'exit-pin')
    exit_record=json_obj(a['exit'])
    need(type(exit_record['rc']) is int and exit_record['rc']==0 and
         type(exit_record['pid']) is int and exit_record['pid']==pid,'exit')
    # Original order is the authenticated main input projection, never evaluated rows.
    yes_pin(sha(a['order']),ref['order_source'],'order-source')
    yes_pin(t['order_decoder_sha'],ref['order_decoder'],'order-codec')
    yes_pin(t['ids_sha'],ref['ids_codec'],'ids-codec')
    yes_pin(t['fold_sha'],ref['fold_source'],'fold-codec')
    triples=t['decode_order'](a['order'])
    need(type(triples) is list and len(triples)==v.length and
         all(type(x) is list and len(x)==3 and type(x[0]) is str and x[0] for x in triples),'order-format')
    keys=tuple(x[0] for x in triples)
    need(len(set(keys))==len(keys),'keys')
    yes_pin(t['identity'](triples),cfg['order_sha'],'order-identity')
    ids=pin(t['ids_digest'](list(keys)))
    yes_pin(ids,ref['ids'],'ids')
    folds=tuple(t['fold_of'](k) for k in keys)
    need(all(type(f) is int for f in folds) and set(folds)==set(range(5)),'folds')
    foldpin=pin(t['identity']([[k,f] for k,f in zip(keys,folds)]))
    yes_pin(foldpin,cfg['folds'],'fold-identity')
    pair=pin(api.entry_digest(keys,folds))
    yes_pin(pair,ref['pair'],'pair')
    seed,receipt,private,_=records[0]
    binding=api.Binding('NDPNet','T1',seed,api.FIRST,receipt,config_pin,v.writer,private,
                        ref['order_source'],ids,t['fold_sha'],pin(ref['rows']),pair)
    api.checked_binding(binding)
    need(binding==ref['expected'],'prior-binding')
    origin=api.Origin(binding,keys,t['ids_digest'],t['fold_of'],t['identity'])
    return records,lambda:origin

@checked
def autobot(index,prior,archives,codecs):
    yes_pin(sha(index),AB_INDEX,'index')
    return _ab(json_obj(index)['AutoBot'],prior,archives,codecs)

def _ab(index,prior,archives,codecs):
    """codec.decode reconstructs the complete preimage AND its committed inventory.
    It must fail for opaque, partial or unsupported product encodings.
    Keys are seed-local, original codec normalizes only authenticated member names.
    """
    need(sorted(index)==sorted(map(str,SEEDS)),'product-roster')
    for m in (prior,archives,codecs):
        need(tuple(m)==SEEDS,'product-order')
    output=[]
    for i,seed in enumerate(SEEDS):
        idx=index[str(seed)]
        need(idx['cited_at']==[112+2*i,122+5*i,123+5*i,124+5*i],'product-reference')
        p=prior[seed]
        a=archives[seed]
        c=codecs[seed]
        for role in ('entry','environment'):
            yes_pin(a[role+'_sha256'],idx[role+'_sha256'],'historical-code')
            need(a[role]==idx[role],'historical-name')
        for item in (a,p):
            need(item['model']=='AutoBot' and type(item['seed']) is int and item['seed']==seed,'ab-seed')
        for role in ('writer','codec','day_order','deployment','issuer'):
            yes_pin(a[role],p[role],'ab-'+role)
        yes_pin(c['sha'],p['codec'],'loaded-codec')
        yes_pin(sha(a['receipt']),p['receipt'],'product-receipt')
        yes_pin(a['product'],idx['products_sha256'],'product-token')
        # Original administrative proof must bind actual scope, version and order.
        preimage,full,context=c['decode'](a['receipt'])
        need(context=={k:a[k] for k in ('model','seed','entry','entry_sha256','environment',
              'environment_sha256','issuer','deployment','writer','day_order','codec')},'product-context')
        yes_pin(sha(preimage),idx['products_sha256'],'product-codec')
        need(type(full) is tuple and full==p['inventory'],'member-proof')
        by_name={}
        for name,h in full:
            need(type(name) is str and name and name not in by_name,'member-unique')
            by_name[name]=pin(h)
        need(all(k in by_name for k in AB_NAMES),'member-required')
        output.append((seed,tuple((k,by_name[k]) for k in AB_NAMES)))
    return tuple(output)
