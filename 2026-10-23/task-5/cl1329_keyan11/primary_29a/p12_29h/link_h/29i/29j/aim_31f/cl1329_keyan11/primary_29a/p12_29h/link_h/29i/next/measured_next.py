"""In-process P12 connection. No file path, network, archive, CLI or output channel for data."""
from pathlib import Path
from hashlib import sha256
import sys

NEXT=Path(__file__).resolve().parent
ROOT=NEXT.parents[5]
COMMON=[["cl1329_keyan11/primary_29a/p12_29h/parts_30p.py", "8469ac5c5eb93d6b3dd980d1f19fa1806f1d1938c695ea798f4049a9b8b996ab"], ["cl1329_keyan11/primary_29a/p12_29h/paired_pool.py", "bb97fbd8f32572d2bc785a7bc6027c6ce909dba6cc8e911c00e06c3a01523dd1"], ["cl1329_keyan11/primary_29a/p12_29h/pool_parts.py", "7a0141cbe48cdbc3551f4dcb1f717d65121e7220cdf1c29022b78555978b9e3c"], ["cl1329_keyan11/primary_29a/p12_29h/bound30p.py", "4faaad7e8c482a7d1abe20f7ba55d0866e0819d9d00fb4c861c04ab7715cb181"], ["cl1329_keyan11/primary_29a/p12_29h/band_k.py", "b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659"],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/chain_i.py",
  "c319ba9b75d0340529340ce665fc0ad50f86ba0c512ac001dbffd381ba2a50ce"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/worlds_i.py",
  "57d7ddcc81b79acd72a892a080672acdf19abcb3c1466f01c338c7a51524179c"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/weights_i.py",
  "08c4adff64cc61b38f6a0bdfd7719a7dbead65eb75b9dbeb43e3fdecb9dc4906"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py",
  "d3536672bfd6951a4f359b30ccf7b60c944872fca9541c3a168ff7b32db49e2f"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
  "5d5deb9f7ec3ec12edbc90bce7fe31d3afb871a370aea9014d772b1ab3e69b9d"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "574ad5338cb0a0843d600651bd45e685e6d0e29d82d49c8957e22c255bece27c"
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
  "dae77538a5a23633ed3800c8726fb85bf16f34264b7998d629ad29b6bd3ba030"
 ]
]
W8_SIMULATION_CUSTODY=["cl1328_wf_origin/p12_29h/fit_h/29i/29k/sealed_k.py","6a02f293a1793321ba5dc26b78db9e5f4e6032181ef6830681315fc0842004ee"]

def require(ok,why):
    if not ok:raise ValueError(why)

def source(pair,mod=None):
    path,digest=pair
    p=ROOT/path
    require(sha256(p.read_bytes()).hexdigest()==digest,'source-'+p.name)
    if mod is not None:require(Path(mod.__file__).resolve()==p,'origin-'+p.name)

MECHANISM={
    'profile':("cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/profile_fields_j.py","ba0c64d21de016ad235da8c3a70114edff254d90b72905b19b7c90169c6808e1"),
    'port':("cl1328_wf_origin/p12_29h/fit_h/29i/port_i.py","327040f12837c77ba4f56154c6d0945e01831bc08646522fe49332e8e27ed98c"),
    'entry':("cl1328_wf_origin/p12_29h/fit_h/29i/entry_i.py","f138d934a6dc4d8bf11b6cb83ece72cec3a70e7901ba6f061d83747dcd27e52a"),
    'writer':("cl1328_wf_origin/p12_29h/fit_h/protected_31f.py","88cf3e340a87756304d950ac84614655d36427adaa1b53d29640cdbf40dac0b5"),
    'rt':("cl1328_wf_origin/p12_29h/fit_h/retain_fold.py","18500282ac5aba59eb1d1a38f6f76c8fbb9c499bd076538f66221d1ba73fe492"),
    'first':("cl1328_wf_origin/p12_29h/fit_h/first_increments.py","2693e554684280f7c0c68653b8ad7588ccdc9c03a7f5a9a977c44f152b99fbbf"),
    'acts':("cl1328_wf_origin/p12_29h/fit_h/29i/29k/sealed_k_acts.py","cde9fc2b73d2bb9e3fb33e519576e096b3221edc3d5e0a52c2eeebf95241ec82"),
    'cust':("cl1328_wf_origin/p12_29h/fit_h/29i/custody_i.py","771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6"),
    'roots':("cl1328_wf_origin/p12_29h/fit_h/29i/origins_i.py","1951cdbeeba26ba9347da99e8bcabc2f51073086c63523c609c4e9db2fadf392"),
    'train':("cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/fast30p/train30p/training_j.py","3eaf56ed1680941c133bfb099ef8bfdd9d28024adf0e58e3cbc7420d513c8c2a"),
    'menu':("cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/menu_fields_j.py","29bfaaef1c2b4bb186205f17c43f033e545ddd74e90d6ba48cb74e87d2116d02"),
    'ledger':("cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/ledger_fields_j.py","06fe7152726b4afe07d0b2c80433ccd9a580ebbb399f637878efb51336d35831"),
    'packet':("cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/packet_fields_j.py","7100a5115c7f3f41173ed1638e113e57ee861ef3c2c45cdc5e4756158c9d1223"),
    'acc':("cl1329_keyan11/mechanism_common_r16_synth_1228/account16.py","0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde"),
    'book':("cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py","6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"),
    'exact':("cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py","377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"),
    'core':("cl1329_keyan11/b2_1226/null_core.py","0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6"),
    's4base':("cl_supp04_paired_futures_20261229/base.py","c9f7af7aad8e3eed421cd7161712e1ac8a922a3c71917ad1314c18cf2816f6fa"),
    's4prod':("cl_supp04_paired_futures_20261229/paired_b3.py","cb0d23536200fe19f2fa9edd98993e274b43ea0fdfb5447b2d362d21524fdb4f"),
    's4cpu':("cl_supp04_paired_futures_20261229/cpu31/paired_cpu.py","6d919f859935cc5bccb2bac26944d987a3a813875280b9b717946c233f3bab91"),
    's4tsv':("cl_supp04_paired_futures_20261229/records/fit.tsv","6b996a7f022fd3481c5f6b9a192783a285b1a1b73d4520a7a6b17952f9c68f63"),
}
WF_KEYS=('rt','first','roots','cust','acts','writer','port','entry')
for key,pair in MECHANISM.items():
    if key not in WF_KEYS:source(pair)
for pair in COMMON:source(pair)
sys.path.insert(0,str(NEXT.parent))
import chain_i as c
from chain_i import w,link,np
for pair in COMMON:
    if Path(pair[0]).stem in sys.modules:source(pair,sys.modules[Path(pair[0]).stem])
# Assemble the approved in-memory computation before accepting any owner input.
from importlib import import_module
from functools import lru_cache
for key in ('ledger','core','acc','s4prod','train'):
    sys.path.insert(0,str((ROOT/MECHANISM[key][0]).parent))

@lru_cache(maxsize=1)
def wayformer_sources():
    """Bind CL1328 code once before the holder's input guard. Cache no input."""
    for key in WF_KEYS:source(MECHANISM[key])
    *_,prep,choose=w.wf_modules()
    mods={}
    for key in WF_KEYS:
        pair=MECHANISM[key]
        name='.'.join(Path(pair[0]).with_suffix('').parts[1:])
        mods[key]=import_module(name)
        source(pair,mods[key])
    return c.NS(prep=prep,choose=choose,first=mods['first'].first_increments,
                retain=mods['rt'].retain_fold,Origin=mods['acts'].Origin,writer=mods['writer'],
                MechanismKeeper=mods['entry'].MechanismKeeper,
                run_owner=mods['entry'].wayformer_31f)

import packet_fields_j as packets, menu_fields_j, ledger_fields_j
from packet_fields_j import mechanism as _complete, readback, QR_FIELDS
import paired_b3 as s4
from cpu31 import paired_cpu as _cpu31
source(MECHANISM['s4cpu'],_cpu31)
Engine31H2 = _cpu31.Engine
for key in ('train','packet','profile','ledger','menu','acc','book','exact','core','s4base','s4prod'):
    pair=MECHANISM[key]
    source(pair,sys.modules[Path(pair[0]).stem])


def _reference(prepared,cursors,wf):
    """Only already authenticated original cursors, one per tag, in the holder."""
    cell,d=prepared.cell,prepared.dev
    require(cell.name=='Wayformer' and set(cursors)==set(c.TAGS),'first-read-tags')
    axis=tuple((k,int(f),bool(m)) for k,f,m in zip(d.window_id,d.fold,d.repl))
    rows=[]
    for j,tag in enumerate(c.TAGS):
        require(int('202610'+tag)==s4.common.SEEDS[j],'seed-code')
        row=wf.first(cursors[tag],tag=tag,cell=cell)
        require(row['tag']==tag and row['axis']==cell.keys==d.window_id,'first-read-axis')
        for arm in packets.OLD:
            col=row['gain_mm'][arm]
            require(col.shape==(d.n,) and np.isfinite(col).all()
                    and not col[~d.repl].any(),'first-read-gain')
        rows.append(row)
    # WF first_increments exports no old per-window gates or gate counts.
    return c.NS(axis=axis,atol_mm=tuple(row['tol_mm'] for row in rows),
                gain_mm={a:np.stack([r['gain_mm'][a] for r in rows]) for a in packets.OLD})

def _native(prepared,acts):
    d=prepared.dev
    donors=s4.K9.first_donor(prepared.tier,d.day,d.v0,d.window_id,d.repl)
    for tag,seed in zip(c.TAGS,s4.common.SEEDS):
        original=prepared.seeds[tag]
        src=acts[tag]
        require(set(src)==set(prepared.cell.live),'action-axis')
        for i in prepared.cell.live:
            r=original.rows[i]
            obj=src[i]
            kind,Y=obj['kind'],obj['Y']
            loc=np.flatnonzero(kind==s4.C.A_REP)
            require(tuple(loc)==r.positions and tuple(np.flatnonzero(kind==s4.C.A_S0))==(0,)
                    and Y.dtype==np.float64 and Y.shape==(len(kind),30,2)
                    and np.array_equal(1000.*Y[0],r.native)
                    and np.array_equal(1000.*(Y[loc]-Y[0]),r.delta),'native-actions')
            modes,k=obj['M6'],obj['k0']
            require(modes.shape==(6,30,2) and 0<=k<6 and np.isfinite(modes).all()
                    and np.array_equal(modes[k],Y[0]),'native-N4')
        yield c.NS(d=d,X=original.X,Y0=original.Y0_m,E=original.E_m,acts=src,donor=donors)

def _wf_gates(cell,held,history):
    """Optional CL1328 projections already authenticated in the same holder.
    Per tag, same_scope=True attests original seed, cohort and gate definition.
    reconstructed contains only independent original-rule full-axis bool masks
    keyed by arm, with axis in the original order. description is the authorized
    original descriptive status and support, never a new request for either.
    """
    keys={'S':'m','CG':'h','N6':'nh'}
    result=[]
    live=np.asarray(cell.live,dtype=np.intp)
    for tag,group in zip(c.TAGS,held):
        gates=dict.fromkeys(keys,'unavailable')
        result.append(gates)
        item=None if history is None else history.get(tag)
        if item is None or item.get('same_scope') is not True:continue
        rebuilt=item.get('reconstructed') or {}
        if rebuilt:
            require(tuple(item['axis'])==tuple(cell.keys) and set(rebuilt)<=set(keys),
                    'wf-original-gate-axis')
        for label,old in rebuilt.items():
            mask=np.asarray(old)
            require(mask.dtype.kind=='b' and mask.shape==(len(cell.keys),),'wf-original-gate')
            actual=np.zeros(len(cell.keys),bool)
            actual[live]=[v.values[keys[label]] for v in group]
            require(np.array_equal(mask,actual),'wf-original-gate')
            gates[label]='reconstructed'
        desc=item.get('description')
        if desc is not None and desc.get('status')=='ok':
            support=desc.get('support')
            if support is not None and len(support)>2 and support[2] is not None:
                n=support[2]
                require(not isinstance(n,(bool,np.bool_)) and isinstance(n,(int,np.integer,float,np.floating))
                        and n==sum(int(v.values['m']) for v in group),'wf-original-S-count')
                if gates['S']=='unavailable':gates['S']='count'
    return tuple(result)

def autobot_sources():
    """Load once at the CL436 code boundary, before the input guard.
    Use the CL436 observer r2, protected writer and owner sequence together.
    """
    base='cl436_womd_reader_implementation/s12/records/'
    owner=base+'cl885_candidate_and_A/candidate/dev35/'
    stage='cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/'
    sources={
        'womdr.writers':(owner+'womdr/writers.py','842c166f9b3375ddfd019f3e2ceec43dfdd95c85f29eec21aa136ab57500347e'),
        'autobot_mechanism_31f':(base+'second_use_r5_interface/autobot_mechanism_31f.py',
            'c958db5a046d3dc52b32a756b4cb0d7e6de44f4a705f4e469e0f2c087a001fd6'),
        'womdr.arms':(owner+'womdr/arms.py','d992bf9389df83396a2813cece20cebe0d984d141519212de729d4f7d233167c'),
        'womdr.provider':(owner+'womdr/provider.py','54b2bae3afa1329cf8194b5eb6e9217d3136496877467c83a3290befb516fb38'),
        'womdr.seed_main':(owner+'womdr/seed_main.py','ccec0841142e029d30a4a069a34611a2e56d2f59a882dce0070c567c6be4727f'),
        'cl298_core':(owner+'cl298/cl298_core.py','47b08583b39b6a12fa7cc1475131f45d0ee80e02c626dfc0fc76ec65bf66922f'),
        'autobot_first_read_compare':(base+'second_use_r5_interface/autobot_first_read_compare.py',
            '78c4c70b10105d15cae66947b1a006fa31555f20124b01d8b99cc775040f607a'),
        'ab_collect_r2':(stage+'ab_collect_r2.py','01c09051cbb51b1e89ea88ad5b97ba9f4358af549bd03d2d5a20d7db5486585d'),
        'autobot_next_r2':(stage+'autobot_next_r2.py',
            '241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c')}
    for pair in sources.values():source(pair)
    sys.path[:0]=[str(ROOT/p) for p in (stage,base+'second_use_r5_interface',owner,owner+'cl298')]
    ports={}
    for name,pair in sources.items():
        ports[name]=import_module(name)
        source(pair,ports[name])
    require(ports['autobot_next_r2'].c is c and ports['ab_collect_r2'].m is sys.modules[__name__],
            'ab-common-module')
    return c.NS(owner=ports['autobot_mechanism_31f'],arms=ports['womdr.arms'],
                run_owner=ports['womdr.seed_main'].run_autobot_mechanism,
                compare=ports['autobot_first_read_compare'],
                collect=ports['ab_collect_r2'],ab=ports['autobot_next_r2'])

def mechanism(prepared,ids,cursors,origin,eng,*,wf_history=None):
    """WF: preload wayformer_sources(), pass the original prepared view,
    authenticated cursors, sealed_k_acts origin and optional _wf_gates input.
    AB: p=autobot_sources(); p.owner.AutoBotMechanismHook(measured_next,ids,
    products,p,eng) calls this once. Use its prepare/run in the original arms
    slot, then finish(protected_writer) once after the third seed.
    """
    require(type(eng) is Engine31H2,'s4-31H2-engine')
    require(len(_team30p.get() or {})==8 and len(ids)==s4.common.PREFIX_ROWS==2000,
            'original-workers-and-draws')
    if type(prepared) is str and prepared=='AutoBot':
        require(wf_history is None,'ab-custody')
        link.paired_h.schedule_ok(ids,len(cursors[s4.common.SEEDS[0]][1]['ids']))
        return origin.collect.ArmPackets(origin,ids,cursors,eng)
    cell,bank=prepared.cell,prepared.bank
    wf=wayformer_sources()
    require(type(origin) is wf.Origin and origin.axis==cell.keys,'wf-acts-origin')
    link.paired_h.schedule_ok(ids,len(cell.keys))
    native=tuple(_native(prepared,origin.acts))
    first=_reference(prepared,cursors,wf)
    def stream():
        for f in wf.choose.iter_folds(prepared,acts=origin.acts):
            snapshot={}
            p=c.wf_packet(prepared,wf.retain(prepared,f,snapshot.update))
            j=c.TAGS.index(p.tag)
            ix=snapshot['index']
            require((snapshot['cell'],snapshot['tag'],snapshot['outer'])==(cell.name,p.tag,p.outer)
                    and np.array_equal(ix,np.flatnonzero(p.test))
                    and snapshot['axis']==tuple(cell.keys[i] for i in ix)
                    and np.array_equal(snapshot['repl'],prepared.dev.repl[ix]),'fold-handoff')
            require(np.array_equal(p.arms['C'].act[ix],prepared.dev.repl[ix]),'wf-C-eligibility')
            for name,pick in p.choices.items():
                idx=snapshot['selected'][name]
                require(f.grids[name][idx] is pick and snapshot['choices'][name]==pick and
                        snapshot['grids'][name][idx] is snapshot['choices'][name],'fold-choice')
            for label in packets.OLD:
                observed=snapshot['arms'][label]['gain_mm']
                require(np.all(np.abs(observed-first.gain_mm[label][j,ix])<=first.atol_mm[j]),
                        'old-fold-gains')
            del snapshot
            p.seed=prepared.seeds[p.tag]
            p.z=native[j]
            p.impl,p.fit,p.atol_mm,p.first=s4,f,first.atol_mm[j],first
            yield p
    out=packets.consume(cell,bank,stream())
    first.gate_sources=_wf_gates(cell,out.held,wf_history)
    cells=[s4.calculate(z,eng,retain_qr=('WOMD','Wayformer',seed))
           for seed,z in zip(s4.common.SEEDS,native)]
    return _complete(prepared,ids,out,first,cells)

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
    """Legacy W8 simulation only. Use wayformer_sources().run_owner for the mechanism."""
    cls=type(origin)
    mod=sys.modules[cls.__module__]
    source(W8_SIMULATION_CUSTODY,mod)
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
