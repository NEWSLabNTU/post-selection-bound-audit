"""In-process P12 connection. No file path, network, archive, CLI or output channel for data."""
from pathlib import Path
from hashlib import sha256
import sys

NEXT=Path(__file__).resolve().parent
ROOT=NEXT.parents[5]
COMMON=[["cl1329_keyan11/primary_29a/p12_29h/parts_30p.py", "96f49eab8a6d5aa3e13f3071b89914b647bf9dbc0711a824b2a31ad5a9f54415"], ["cl1329_keyan11/primary_29a/p12_29h/paired_pool.py", "bb97fbd8f32572d2bc785a7bc6027c6ce909dba6cc8e911c00e06c3a01523dd1"], ["cl1329_keyan11/primary_29a/p12_29h/pool_parts.py", "f684b3a5b383d44fd2d9b5baa319b4e7adc4232f4d13b2f46ca0ced004f701e2"], ["cl1329_keyan11/primary_29a/p12_29h/bound30p.py", "4b6a35de5948c7ac9323f05a3e93cc390c7331ce993b5fc394d1dee2a71043f2"], ["cl1329_keyan11/primary_29a/p12_29h/band_k.py", "b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659"],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/chain_i.py",
  "74f4b907e2dd19bb03ec292b9fae8ebe7942ce0f9c72082e25f801c32b16b7fb"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/worlds_i.py",
  "e374937b52644def0518c1d4c03b2cbbe49985d0ec96f9d81b1d4b309e38813e"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/weights_i.py",
  "08c4adff64cc61b38f6a0bdfd7719a7dbead65eb75b9dbeb43e3fdecb9dc4906"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py",
  "08a8217f36549caed26c54eb1446f0fc58bc50d8c6e1f06ef61de15c18db755c"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
  "0a7e85082afc6ad440aca0b55c6a1deb675346a85a99be31bde722fd0b7fa323"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "3f74cdeea97bf91c4df30066680a2e2eec1586626e920f1b6e8ba4ef1ba256fa"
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
CUSTODY=["cl1328_wf_origin/p12_29h/fit_h/29i/29k/sealed_k.py","6a02f293a1793321ba5dc26b78db9e5f4e6032181ef6830681315fc0842004ee"]

def require(ok,why):
    if not ok:raise ValueError(why)

def source(pair,mod=None):
    path,digest=pair
    p=ROOT/path
    require(sha256(p.read_bytes()).hexdigest()==digest,'source-'+p.name)
    if mod is not None:require(Path(mod.__file__).resolve()==p,'origin-'+p.name)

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

from parts_30p import _current as _team30p

def _job(take,reduce_world,report):
    require(len(_team30p.get() or {})==8,'parallel-team')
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
