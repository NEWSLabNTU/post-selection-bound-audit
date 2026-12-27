"""In-domain adapters. Invoke only behind the separately approved existing launcher.
The parent supplies a real reviewed grant and receipts. No local fallback for those checks."""
from pathlib import Path
from contextlib import nullcontext
from .binding import PINS,SEEDS,need
from .facts import ORIGINS
from .order_origin import SOURCE
from . import sources as src, archive, order, train_private

class Bound:
    def __init__(self,parent,job):
        need(job in ('TRAIN','ORDER','REREAD') and parent.verified_session(job) is True)
        self.job,self.parent=job,parent
        self.used=set()
    def __getattr__(self,key):
        return getattr(self.parent,key)
    def pinned_adapter_factory(self,stage,seed):
        need(stage==self.job and seed in SEEDS and seed not in self.used)
        self.used.add(seed)
        R,A=self.parent.verified_p6_code(stage)
        if stage=='TRAIN':
            factory,path=src.training_factory(R,self.parent.manifest(seed),seed)
        else:
            need(stage=='ORDER')
            p=self.parent.p7_release(seed)
            need(p['seed']==seed and p['landing_manifest_sha256']==ORIGINS[seed]['sha'])
            need(all(p[k]==SOURCE[seed][k] for k in ('landing','checkpoint','config')))
            need(p['checkpoint_sha256']==PINS[seed]['checkpoint'] and p['config_sha256']==PINS[seed]['config'])
            files,rows=R.landing(p)
            need(rows[p['checkpoint']]==PINS[seed]['checkpoint'] and rows[p['config']]==PINS[seed]['config'])
            factory,path=R.model_factory(files,rows),files/p['checkpoint']
        return A,factory,path,'cuda:0'
    def _open(self,job,seed,seal):
        need(self.job==job and seed in SEEDS and seal==PINS[seed]['F_seal'])
        need(self.parent.check_seed_order(job,seed) is True)
        H,A,L,path,h=self.parent.accepted_cache_and_code(job,seed)
        need(str(path)==SOURCE[seed]['action_cache'] and h==SOURCE[seed]['action_cache_index_sha256'])
        return src.order_sources(H,A,L,seed,Path(path),h)
    def open_pinned_P7(self,seed,seal):
        return self._open('ORDER',seed,seal)
    def independent_open(self,seed,seal):
        return self._open('REREAD',seed,seal)
    def fresh_order_output(self,seed):
        need(self.job=='ORDER' and seed in self.used)
        root,header=self.parent.order_destination(seed)
        need(header['seed']==seed and header['pins']==PINS[seed])
        return nullcontext(archive.Writer(root,header))
    def authenticated_order_archive(self,seed):
        need(self.job=='REREAD')
        path,h,header=self.parent.accepted_order(seed)
        need(header['seed']==seed and header['pins']==PINS[seed])
        return nullcontext(archive.Reader(path,h,header))
def private(parent):
    # Claims and validates TRAIN before opening configuration or model inputs.
    return train_private.guarded(Bound(parent,'TRAIN'))
def produce(parent):
    site=Bound(parent,'ORDER')
    for s in SEEDS:
        result=order.order(site,s)
        need(parent.commit_order(s,result) is True)
        # Drop per-seed objects. No automatic repeat or automatic signing.
    return parent.exit_receipt()
def verify(parent):
    site=Bound(parent,'REREAD')
    return tuple(order.reread(site,s) for s in SEEDS)
