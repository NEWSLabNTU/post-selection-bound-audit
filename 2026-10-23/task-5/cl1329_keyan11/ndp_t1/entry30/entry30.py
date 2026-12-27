"""Passive NDPNet-only T1 interface. No command, credentials, provider, registry,
deployment, or file sink. Call in a fresh, externally verified private host only.
"""
import hashlib,json,sys
from pathlib import Path
from contextlib import contextmanager
from accept30 import Receipt,SEEDS,need

READER='a7f7d9516b62c278edbd3c3bbadf3d8f9e245c10b950d9508fb8e43a234715f1'
SOURCE_MAP='72a19d104199d4acf80bda8c727ce51a40a96c73906b92a615231c8d15c144ef'
MODULES={'training30':'f08b7957ab027cf34904fac3a98342738b20d4d4363da27db4e41558c83b8191',
         'env_link_pc':'7d1c2932a1aa85156ac74cf4cc1a8ae4bfdd9a770a8cb996870dafdef3d46cde',
         'bind_pc':'269ec51e409d642d656afd886273b8fccfaf8c3c1ed4be201be44a0dc75666ff'}
def sha(b): return hashlib.sha256(b).hexdigest()

def version():
    import main,parent30,paper1309,paper23,paper24,paper29,training30,env_link_pc,bind_pc
    for name,h in MODULES.items(): need(sha(Path(sys.modules[name].__file__).read_bytes())==h)
    code=main.code()
    raw=json.dumps(code,sort_keys=True,separators=(',',':')).encode()+b'\n'
    need(len(code)==65 and sha(raw)==READER==bind_pc.READER==training30.READER==env_link_pc.READER)
    need(SOURCE_MAP==env_link_pc.SOURCE==training30.SOURCE_MAP)
    need(parent30.paper1309 is paper1309 and tuple(main.SEEDS)==SEEDS)
    return code,paper23.HEAD+paper24.EXTRA+paper29.SIGNED

def evidence_link(cfg,evidence,reviewed,projection,inventory,code):
    import parent30,bind_pc,env_link_pc
    need(cfg['scope']=='T1' and cfg['model']=='NDPNet' and cfg['review_only'] is False)
    need(sha(inventory)==cfg['numeric_inventory_sha256']!=SOURCE_MAP)
    need(env_link_pc.compare(cfg,evidence,inventory,reviewed)==sha(inventory))
    ref=parent30.require_refs(cfg)
    need(cfg['ledgers']==ref)
    fields=dict(parent30.INPUTS,code=code,fixed_output=bind_pc.FIXED,model='NDPNet',scope='T1',ledgers=ref)
    source=env_link_pc.fields(reviewed['source_map_bytes'])
    fixed={s:v['fixed'] for s,v in source['per_seed'].items()}
    bind_pc.compare(fields,fixed,cfg,evidence,projection,reviewed)

class Runtime:
    """Delegate one immutable authorization to the existing host. Never award a pass."""
    def __init__(self,host,pin,cfg,training,summary,reviewed,projection,inventory,code):
        need(host.scope=='T1')
        self.scope='T1'
        self.host,self.pin,self.cfg=host,pin,cfg
        self.training,self.paper_summary=training,summary
        self.link=(reviewed,projection,inventory,code)
        self.linked=False
        self.finished=False
        self.receipts={}
        self.active=None
        self.used=set()
        self.released=host.released
        self.verify=host.verify
        self.verified_evidence=host.verified_evidence
        self.training_disposition=training.training_disposition
        self.bound_table=training.bound_table
    def audited_inputs(self,pin):
        need(not self.linked and pin==self.pin)
        e=self.host.audited_inputs(pin)
        evidence_link(self.cfg,e,*self.link)
        self.linked=True
        return e
    def training_profile_disposition(self,pin,seed,ck):
        need(self.linked and pin==self.pin and not self.finished)
        result=self.training.training_profile_disposition(pin,seed,ck)
        if seed==SEEDS[-1]:
            need(self.training.finish() is True)
            self.finished=True
        return result
    @contextmanager
    def reserve(self,pin,seed,scope):
        need(self.finished and self.linked and pin==self.pin and scope==self.scope)
        i=len(self.receipts)
        need(self.active is None and i<len(SEEDS) and seed==SEEDS[i] and len(self.used)==i)
        self.used.add(seed)
        with self.host.reserve(pin,seed,scope) as src:
            self.active=(seed,src)
            try:
                yield src
                need(seed in self.receipts)
            finally:self.active=None
    def source_matches(self,pin,seed,src,kind):
        need(self.active is not None and self.active[0]==seed and src is self.active[1])
        need(pin==self.pin and kind=='signed_main')
        return self.host.source_matches(pin,seed,src,kind)
    def accept(self,seed,receipt):
        need(self.active is not None and self.active[0]==seed and seed not in self.receipts)
        need(type(receipt) is str and len(receipt)==64 and bytes.fromhex(receipt).hex()==receipt)
        # Original host commits or raises. Explicit rejection is never ignored.
        result=self.host.accept(seed,receipt)
        need(result is None or result is True)
        self.receipts[seed]=receipt

def bind(cfg,pin,host,out,*,reviewed,projection,inventory,admission,train_refs,source_match,
         load_once,primary,supplement):
    """All arguments except the consumers originate in the separately verified host.
    No grant inferred from a projection, a PC source map or a training reference.
    Returns the single-use call and the original delivery state for exception handling.
    """
    import main,parent30,paper1309,training30,env_link_pc
    code,header=version()
    need(main.identity(cfg)==pin and cfg['code']==code and cfg['fixed_output']==env_link_pc.FIXED)
    need(cfg['numeric_inventory_sha256']==sha(inventory)!=SOURCE_MAP)
    need(admission['source_map_sha256']==reviewed['source_map_sha256']==SOURCE_MAP)
    training=training30.bind(cfg,pin,train_refs=train_refs,source_match=source_match,
                             admission=admission,load_once=load_once)
    sink=paper1309.PaperSummary(pin,'NDPNet')
    rt=Runtime(host,pin,cfg,training,sink,reviewed,projection,inventory,code)
    receipt=Receipt(pin,sink,cfg['training_status'],header,primary,supplement)
    handoff,state=parent30.bind(cfg,pin,rt,out,receipt.first,receipt.extra)
    def once():
        # Never expose j, private rows or decomposition to the administrative channel.
        j=handoff()
        need(tuple(rt.receipts)==SEEDS and j['receipts']==rt.receipts)
        need(receipt.accepted and state.primary_accepted and main.identity(cfg)==pin)
        need(tuple(j['passing'])==sink.table.passing and len(j['gates'])==3)
        need(tuple(s for s,g in zip(SEEDS,j['gates']) if g['pass'] is True)==sink.table.passing)
        return dict(primary='accepted',supplement=receipt.side)
    return once,state,receipt
