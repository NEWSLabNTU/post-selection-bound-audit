"""Passive NDPNet-only T1 interface. No command, credentials, provider, registry,
deployment, or file sink. Call in a fresh, externally verified private host only.

Version r3 (research 11, 2026-12-23, ndp_t1/r3): adds flags31 (pinned in MODULES) and runs the single handoff inside
flags31.attached(main), which writes each window's N6 acted flag and S eligibility into the restricted private rows
(answer ANSWER_KEYAN11_ACTED_FLAGS_20261222.md, c2d3279f...).  No reader byte and no other check changed.

Version r4 (research 11, 2026-12-23, ndp_t1/r4/entry32): copies r3 (entry30.py 4d10f33d...) and adds fde33 (pinned in
MODULES) around the same single handoff: the five endpoint aggregates of supplement 4 (SUPP04_MTR_WOMD_FDE_AGGREGATES_
20261222.md, 20ccf52c...) section 1, written only under <out>/endpoint_aggregates/ (dispatch DISPATCH_NDP_T1_PREP_
20261223.md, fac015c0..., section 5; owner: "终点误差：要加").  accept30.py and flags31.py are r3's bytes.  No reader
byte and no other check changed.

Version r5 (research 11, 2026-12-23, ndp_t1/r5/entry35): copies r4 (entry32.py e2bb3e33...) and adds win35 (pinned in
MODULES), entered before flags31 and fde33 around the same single handoff: the per-window quantities of supplement
SUPP01_NDP_T1_RUNTIME_20261223.md (b26f3df4...) section 3 (N6 signed projection before the threshold and the fold
threshold; the mean per-frame length in mm of the residual predicted by the fit N6 chose and by the fit S chose),
written only into the restricted private rows of view F0-29 (owner 20:50: "要").  accept30.py, flags31.py and
fde33.py are r4's bytes.  No reader byte and no other check changed.

Version r6 (research 11, 2026-12-23, ndp_t1/r5/entry36): copies r5 (entry35.py 3c9bb7a2...) and adds seal36 (pinned in
MODULES), entered first, before win35, flags31 and fde33: before each seed's policy training it writes the seed's
private files without the policy controls into <out>/early_seal/<seed>/, and after main.private compares them with the
final files (SUPP02_NDP_T1_MEMORY_AND_EARLY_SEAL_20261223.md, ed9732bc..., section 2).  win35.py, accept30.py,
flags31.py and fde33.py are r5's bytes.  No reader byte and no other check changed.

Version r7 (research 11, 2026-12-24, ndp_t1/r5/entry37): copies r6 (entry36.py 785a348c...) with seal37 in place of
seal36 (seal37 lets the rows' object-id lists 'slots' and 'outside' pass its no-coordinates check when every entry is an
integer; on 241 the r07 walk refused every seal on them).  No other change.
"""
import hashlib,json,sys
from pathlib import Path
from contextlib import contextmanager
from accept30 import Receipt,SEEDS,need

READER='bda06337ac494eb15a91ac16c0151ddd5f5974cc058bdc8e159d6d2bc6ef1dd2'
SOURCE_MAP='72a19d104199d4acf80bda8c727ce51a40a96c73906b92a615231c8d15c144ef'
MODULES={'training30':'c8bd921fec4c374d0ce12a3019c1da5c66935c882c5774a6e092f784c522c166',
         'env_link_pc':'e281b54a525a8661be2e8cc873efb107e27e4ec65f0be8f3736cfc14ac0e8b04',
         'bind_pc':'656282b4a54898755ad4ae7669e6a9fb31a3d1be3ce5f31c4158809db735e834',
         'flags31':'4e81e2c8d75bafb70e73661377b347e3d754111d1e32b509156ec930abaea2bc',
         'fde33':'cb9293281c3e3270f6d00cdaeaa3485ae65e76924a0f78d9f3d36fa54a18a1a4',
         'win35':'b400a7d51a23ca9b94b06b5f7efb0d1962d2e2a758c47e3b9778649d13673356',
         'seal37':'c96bcfd6f0475c7cdc9a0cd0db8c1addd3d49eb55955de2ee3166659150ce01a'}
def sha(b): return hashlib.sha256(b).hexdigest()

def version():
    import main,parent30,paper1309,paper23,paper24,paper29,training30,env_link_pc,bind_pc,flags31,fde33,win35,seal37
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
    import main,parent30,paper1309,training30,env_link_pc,flags31,fde33,win35,seal37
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
        with seal37.attached(main,out), win35.attached(main), flags31.attached(main), fde33.attached(main,out):
            j=handoff()
        need(tuple(rt.receipts)==SEEDS and j['receipts']==rt.receipts)
        need(receipt.accepted and state.primary_accepted and main.identity(cfg)==pin)
        need(tuple(j['passing'])==sink.table.passing and len(j['gates'])==3)
        need(tuple(s for s,g in zip(SEEDS,j['gates']) if g['pass'] is True)==sink.table.passing)
        return dict(primary='accepted',supplement=receipt.side)
    return once,state,receipt
