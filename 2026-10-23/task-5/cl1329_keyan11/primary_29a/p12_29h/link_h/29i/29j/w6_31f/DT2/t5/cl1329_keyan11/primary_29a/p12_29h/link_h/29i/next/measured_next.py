"""In-process P12 connection. No file path, network, archive, CLI or output channel for data."""
from pathlib import Path
from hashlib import sha256
import sys

NEXT=Path(__file__).resolve().parent
ROOT=NEXT.parents[5]
COMMON=[
 [
  "cl1329_keyan11/primary_29a/p12_29h/band_k.py",
  "b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/bound30p.py",
  "4faaad7e8c482a7d1abe20f7ba55d0866e0819d9d00fb4c861c04ab7715cb181"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/paired_pool.py",
  "bb97fbd8f32572d2bc785a7bc6027c6ce909dba6cc8e911c00e06c3a01523dd1"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/parts_30p.py",
  "8469ac5c5eb93d6b3dd980d1f19fa1806f1d1938c695ea798f4049a9b8b996ab"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/pool_parts.py",
  "7a0141cbe48cdbc3551f4dcb1f717d65121e7220cdf1c29022b78555978b9e3c"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/chain_i.py",
  "e53189993d7e0d910913c3d5d0b097e0b56dfbf0ae118050d3dc331e5fbf8234"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/worlds_i.py",
  "72f42af3a60cce1e199b0b2458e73047da31b59ae00d0adb7fb6db05f9cd4d5d"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/weights_i.py",
  "08c4adff64cc61b38f6a0bdfd7719a7dbead65eb75b9dbeb43e3fdecb9dc4906"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py",
  "6f07deed957843fea9b9605b99ada3461649d6a9fc74aa17c1d74206cd686a48"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
  "a946a57367f14263ff8c672d2ac843c4bcf5f3f32a40698bf8391b9c13b31f59"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "cb9981fd6265331430d94e32728da9851cdb1c24dea5d9fffa79c0a18be72612"
 ],
 [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "b283eaf49b70d0a3200b73e97508e983181b5f8fad5af0b8c96e55ab1beea85f"
 ],
 [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "76d30b76a7593dbb38bc03bac84b554d1e018d870929d15250cad2ccfc352555"
 ],
 [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ],
 [
  "cl1328_wf_origin/p12_29h/wf29h.py",
  "9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f"
 ],
 [
  "cl1328_wf_origin/p12_29h/wire29h.py",
  "b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"
 ],
 [
  "cl1328_wf_origin/p12_29h/fit_h/kernels.py",
  "2a4c242db5a662925edef40396f05ff8aba94cfc1697649e0e769f5d1dc4eba9"
 ],
 [
  "cl1328_wf_origin/p12_29h/fit_h/prepare_h.py",
  "bc2b8967fd29d454370f4093b01d3fddb2f1425fd022114a6b39228244d0ea75"
 ],
 [
  "cl1328_wf_origin/p12_29h/fit_h/choose_h.py",
  "e3fb02498a43adce10c34e4521acaf30537f11f8fbfc3f87a252839e924d7d28"
 ]
]
CUSTODY=["cl1328_wf_origin/p12_29h/fit_h/29i/custody_i.py","771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6"]

def require(ok,why):
    if not ok:raise ValueError(why)

def source(pair,mod=None):
    path,digest=pair
    p=ROOT/path
    require(sha256(p.read_bytes()).hexdigest()==digest,'source-'+p.name)
    if mod is not None:require(Path(mod.__file__).resolve()==p,'origin-'+p.name)

MECHANISM={
    's4cpu':("cl_supp04_paired_futures_20261229/cpu31/paired_cpu.py","6d919f859935cc5bccb2bac26944d987a3a813875280b9b717946c233f3bab91"),
    'profile':("cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/profile_fields_j.py","ba0c64d21de016ad235da8c3a70114edff254d90b72905b19b7c90169c6808e1"),
    'train':("cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/training_j.py","3eaf56ed1680941c133bfb099ef8bfdd9d28024adf0e58e3cbc7420d513c8c2a"),
    'packet':("cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/packet_fields_j.py","2566e525fea340c2e40d15edd4802ee840f90ebc6e9e39a05e1e14377bfb7e0c"),
    'ledger':("cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/ledger_fields_j.py","fc261ba513ac88bfa45d7504f72e362222249f9ca74b176dab77d3c038420d7a"),
    'menu':("cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/menu_fields_j.py","29bfaaef1c2b4bb186205f17c43f033e545ddd74e90d6ba48cb74e87d2116d02"),
    's4base':("cl_supp04_paired_futures_20261229/base.py","c9f7af7aad8e3eed421cd7161712e1ac8a922a3c71917ad1314c18cf2816f6fa"),
    's4prod':("cl_supp04_paired_futures_20261229/paired_b3.py","cb0d23536200fe19f2fa9edd98993e274b43ea0fdfb5447b2d362d21524fdb4f"),
    's4tsv':("cl_supp04_paired_futures_20261229/records/fit.tsv","6b996a7f022fd3481c5f6b9a192783a285b1a1b73d4520a7a6b17952f9c68f63"),
}
for pair in MECHANISM.values():source(pair)
sys.path.insert(0,str((ROOT/MECHANISM['s4prod'][0]).parent))
from cpu31 import paired_cpu as _cpu31
source(MECHANISM['s4cpu'],_cpu31)
Engine31H2 = _cpu31.Engine

for pair in COMMON:source(pair)
sys.path.insert(0,str(NEXT.parent))
import chain_i as c
from chain_i import w,link,np
for pair in COMMON:
    if Path(pair[0]).stem in sys.modules:source(pair,sys.modules[Path(pair[0]).stem])

def only_once(origin):
    # Do not access the lazy view, even via hasattr, before read_cell returns.
    def take():
        nonlocal origin
        current=origin
        require(current is not None,'consumed')
        origin=None
        data=current.read_cell()
        require(data['cell']==current.cell=='Wayformer' and current.name=='F0','wf-scope')
        require(data['axis']==current.axis and len(set(current.pins))==len(current.axis),'wf-anchors')
        return data,current,None
    return take

def fitted(src,bank):
    # Use the same fit iterator, not an additional port_i.fit pass.
    def packets():
        for p in c.wf_stream(src,bank):
            for arm,spec in [(p.arms['S'],'S'),(p.arms['Sdonor'],'Sdonor'),(p.T,'S'),(p.R,'Sdonor'),
                             (p.arms['CG'],'CG'),(p.arms['N6'],'N6')]:
                raw=arm.score
                require(np.array_equal(arm.act,np.isfinite(raw)&(raw>p.choices[spec]['tau'])),'wf-metres-gate')
            yield p
    return c.consume(src.cell,bank,packets())

def _job(take,reduce_world,report):
    """A single job owns this report. All arrays stay in the calling process."""
    require(type(report) is dict and not report,'fresh-report')
    meter=link.Meter()
    result={}
    report.update(completed=[],terminal='pending-external-exit',failure_class=None)
    try:
        with meter.measure(report):
            with meter.stage('read'):
                data,view,side=take()
            with meter.stage('project-and-draw'):
                src=w.basis(data,view,side)
                del data,side
                ids=link.paired_h.schedule(len(src.cell.keys))
                ids.setflags(write=False)
            for code,_ in w.ORDER:
                with meter.stage(code+'/generate'):
                    bank=src.bank(code)
                with meter.stage(code+'/fit-combine'):
                    out=reduce_world(src,bank)
                with meter.stage(code+'/fixed'):
                    fixed=c.fixed_bands(src.cell,out,ids)
                with meter.stage(code+'/profile'):
                    profile=link.paired_h.paired(src.cell,out.rows,ids)
                    require(profile[4]['draws']==len(ids)==2000,'draw-count')
                result[code]=(out,c.NS(fixed=fixed,profiled=profile))
                report['completed'].append(code)
        return result
    except BaseException as e:
        report['failure_class']=type(e).__name__
        raise
    finally:
        stages=report.get('stages',meter.rows)
        report.setdefault('stages',stages)
        report['failed_stages']=[k for k,r in stages.items() if r['status']!='ok']
        report['sample_misses']=stages['total']['misses'] if 'total' in stages else None
        report['unmeasured']=[k for k,r in stages.items() if not r['samples'] or r['seconds'] is None]

def wayformer(origin,report):
    """Trusted process supplies a fresh custody_i.Origin(keeper). No second reader."""
    cls=type(origin)
    mod=sys.modules[cls.__module__]
    source(CUSTODY,mod)
    require(cls is mod.Origin,'wf-class')
    require(mod.wf is w.wf_modules()[0],'wf-single-package')
    return _job(only_once(origin),fitted,report)

def after_wait(report,returncode):
    """Supervisor only. Pass the actual waited worker exit code. Never infer it from report."""
    require(type(returncode) is int and report['terminal']=='pending-external-exit','wait-once')
    full=report['completed']==[k for k,_ in w.ORDER]
    ok=(returncode==0 and full and not report['failure_class'] and not report['failed_stages']
        and not report['unmeasured'] and not report['sample_misses'] and report.get('resource_error') is None)
    return dict(report,worker_exit=returncode,terminal='ok' if ok else 'incomplete')
