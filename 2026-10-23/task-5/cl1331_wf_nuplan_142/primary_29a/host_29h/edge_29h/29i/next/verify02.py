"""PC unit checks for NEXT #3. Artificial control values, no numerical calls."""
from dataclasses import replace
from hashlib import sha256
from importlib.util import find_spec, spec_from_file_location, module_from_spec
from pathlib import Path
from types import SimpleNamespace as NS
import json
import sys
import traceback

D=Path(__file__).resolve().parent
T=D.parents[5]
R=D/'records'


def test(key,actual,wanted):
    print(key,'observed',actual,'expected',wanted,file=out,flush=True)
    if actual != wanted:
        raise AssertionError(key)


def reject(key,fn,cls,text):
    try:
        fn()
    except cls as error:
        test(key,str(error),text)
    else:
        raise AssertionError(key+' continued')


def digest(raw):
    return sha256(raw).hexdigest()


def impossible(*a,**kw):
    raise AssertionError('no production callback')


class Lost(Exception):
    pass


class OuterDouble:
    """Artificial host boundary for stream / hold tests only.
    No score, calibration, receipt generation, registry or readback.
    """
    def __init__(self):
        self.pending=self.last_witness=self.last_confirmed=None
        self.state='NEW'

    def use(self,lib,scope,packs,day,versions,observed,site,stream,*,order,current,
            installed,reader,host_budget,read_budget):
        test('site host unchanged',site.host is installed['host'][0],True)
        test('p7 unchanged',site.p7 is installed['p7'][0],True)
        test('two cores distinct',site.inputs.core is lib.core,False)
        test('site inputs',site.inputs.exposure is sys.modules['wf.r2.exposure'],True)
        current(order,'before_attempt',{})
        external=site.enter(scope)
        try:
            current(order,'install',{})
            test('installed',external.valid(observed,'install'),True)
            def one(value):
                test('unscored hand token',value,'one')
            stream(one)
            if scope.batch=='lost':
                # One synthetic purpose only. Exercise the original writer and
                # lookup boundary. This does not exercise real CL812.
                writer=sys.modules['file29'].Writer(order.directory,site.identity)
                writer.begin(order.binding)
                boundary=sys.modules['service_link'].Outputs(
                    lib.parent,scope,order.binding,writer,reader,
                    lambda stage:current(order,stage,{}))
                self.pending='primary'
                self.state='HOLD_AFTER_CREATE'
                boundary.put_once(scope,'primary',b'one artificial token')
                self.last_witness='lookup.primary'
                boundary.read(scope,'primary')
                raise AssertionError('independent lookup must raise')
            self.state='RETURNED'
            self.last_confirmed='bilateral'
            self.last_witness='meter.returned'
            # Only a hand-made indication of an impossible success, no receipt.
            if scope.batch=='pending':
                self.pending='primary'
            return 'sentinel'
        finally:
            external.release()


def world(w, loaded, case, short=False):
    api=sys.modules['host29h']
    service=sys.modules['service_link']
    if short:
        fake=NS(Host241=OuterDouble,Assignment=api.Assignment,resource29g=api.resource29g,service=service)
        lane=w._Session(fake,loaded._lib,loaded._versions,loaded._inputs,loaded._installed_modules)
    else:
        # New isolated fixture per case. No reload and no edits to any module.
        lane=w._Session(api,loaded._lib,loaded._versions,loaded._inputs,loaded._installed_modules)
    root=R/'v2'/('artificial_'+case)
    root.mkdir()
    taken=root/'attempt'
    if case=='occupied':
        with taken.open('xb') as f:
            f.write(b'already used')
        before=taken.stat()
    day=b'artificial-day'
    labels=('primary','prior','forced','bilateral')
    versions=service.version_pairs(loaded._versions)
    seeds=service.SYSTEMS
    auth=lane.Binding(service.DOMAIN,case,31,digest(b'pkg'),digest(b'[["w","x"]]'),
        digest(day),tuple((s,digest(str(s).encode())) for s in seeds),versions,
        tuple((s,'hand-'+s) for s in service.EXTERNAL),'art-writer','art-reader')
    order=lane.Assignment(auth,str(root),'cut',lane.Shape(1,1,0,30,1,0))
    scope=lane.Scope(case,31,auth.package,auth.keys,auth.day,(('w','x','r','c','d','v','t',()),))
    row=dict(key='w',recording='r',city='c',day='d',vehicle='v',date='t')
    packs={s:dict(system=s,ledger_sha=pin,windows=[dict(window_id='x',actions=[{}])],
                 metadata=dict(rows=[row]),private=dict(window_id=('x',))) for s,pin in auth.systems}
    z=dict.fromkeys(api.resource29g.old.STAGES,0)
    hb=dict(scope='cut',operator=auth.writer_id,ram='M',disk='V',reuse=[],ptr=8,unit=256,
            pools={k:dict(base=0,free=10**7,charged=[],promises=[]) for k in ('M','V')},
            days=dict(D0=1,D1=1,D2=0),lengths=dict.fromkeys(labels,64),
            workspace=z,ram_extra=z,disk_extra=z)
    rb=dict(scope='cut',operator=auth.reader_id,ram='M',disk='V',ram_extra=z,disk_extra=z)
    events=[]
    def current(a,stage,bill):
        test('same assignment '+stage,a is order,True)
        events.append('check.'+stage)
        return not ((case=='revoked' and stage=='before_attempt') or
                    (case=='withdraw' and stage=='install'))
    def position(a):
        test('position order',a is order,True)
        events.append('position')
        i=events.count('position')
        if case=='late' or (case=='moved' and i==3) or (case=='late_emit' and i==3):
            return 1
        return 0
    def release():
        events.append('release')
        if case=='uncertain':
            raise Lost('release unknown')
    def enter(sc):
        test('scope',sc is scope,True)
        events.append('acquire')
        return NS(binding=replace(auth),valid=lambda b,s:b==auth,release=release)
    def emit(accept):
        events.append('emit')
        accept('one')
    def lookup(b,k):
        test('independent request only',(b is auth,k),(True,'primary'))
        events.append('lookup')
        raise Lost('ack lost')
    inputs=NS(comparison=None,actual=None,roster={},exposure_bytes=b'',exposure_sha='')
    ports=NS(identity=auth.writer_id,inputs=inputs,enter=enter,encode=impossible,
             ret=NS(save=impossible),means=NS(save=impossible),open_new=impossible,
             open_means=impossible,check_saved=impossible,predictions=NS(check=impossible),
             scale=None)
    kw=dict(order=order,observed=replace(auth),scope=scope,packs=packs,day=day,services=ports,
            producer=NS(position=position,emit=emit),current=current,
            reader=NS(identity=auth.reader_id,lookup=lookup),host_budget=hb,read_budget=rb)
    print('CASE',case,'outer-double' if short else 'original through stop',file=out,flush=True)
    act=lambda:lane.run_once(**kw)
    outcomes={'late':(w.Hold,'late producer'),'moved':(w.Hold,'late producer'),
        'revoked':(w.Hold,'withdrawn'),'withdraw':(w.Hold,'withdrawn'),
        'occupied':(sys.modules['file29'].Stop,'occupied'),
        'lost':(Lost,'ack lost'),'pending':(w.Hold,'incomplete confirmation'),
        'uncertain':(Lost,'release unknown'),'late_emit':(w.Hold,'late producer')}
    if case=='clean':
        test('return token',act(),'sentinel')
    else:
        reject('stop '+case,act,*outcomes[case])
    status=lane.status()
    test('end',status['state'],'RETURNED' if case=='clean' else 'HOLD')
    held=case in ('moved','withdraw') or short
    test('lease',status['lease'],('RELEASE_UNKNOWN' if case=='uncertain' else 'RELEASED')
          if held else 'NOT_ENTERED')
    test('events',(events.count('acquire'),events.count('release'),events.count('emit'),
          events.count('lookup')),(int(held),int(held),int(short and case!='late_emit'),int(case=='lost')))
    test('original attempt',taken.exists(),case in ('moved','occupied','withdraw','lost'))
    if case=='occupied':
        after=taken.stat()
        test('untouched marker',(before.st_ino,before.st_mtime_ns,before.st_size),
             (after.st_ino,after.st_mtime_ns,after.st_size))
    if case=='lost':
        test('unconfirmed primary',(status['last_confirmed'],status['pending'],status['last_witness']),
             (None,'primary','lookup.primary'))
        test('preserve only primary',sorted(p.name for p in root.iterdir()),
             ['attempt','primary.body','primary.commit'])
    previous=list(events)
    reject('second rejected',act,w.Hold,'session spent')
    test('unchanged after second',(events==previous,lane.status()==status),(True,True))
    print('trace',events,status,file=out,flush=True)


def main():
    test('prior static check',(R/'deploy.txt').read_text(encoding='utf-8').splitlines()[-1],
         'RESULT: PASS')
    p=D/'writer29i.py'
    test('program',digest(p.read_bytes()),'a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e')
    spec=spec_from_file_location('candidate_writer_29i',p)
    w=module_from_spec(spec)
    spec.loader.exec_module(w)
    manifest=(D/'DEPLOY29I.json').read_bytes()
    test('manifest',digest(manifest),'34d4aad6b6757ea15d1e44764febdcdd1092ad0c0e9c00bbf91454aef9df59d7')
    info=json.loads(manifest)
    members={r['member']:(T/r['source']).read_bytes() for r in [info['versions']]+info['modules']}
    plan,fixed=w.verify(manifest,members)
    test('verified references',sum(fixed[k] is members[k] for k in members),49)
    reject('changed manifest',lambda:w.verify(manifest+b' ',members),w.Hold,'manifest')
    omit=plan['modules'][0]['member']
    reject('lost entry',lambda:w.verify(manifest,{k:v for k,v in members.items() if k!=omit}),
           w.Hold,'inventory')
    roles={r['role']:r['member'] for r in plan['modules']}
    reject('wrong CL240',lambda:w.verify(manifest,
           {**members,roles['core']:members[roles['cl240_core']]}),w.Hold,'member digest')
    test('no early imports',[n for n in plan['packages'] if n in sys.modules],[])
    test('dependencies visible',[(x,find_spec(x) is not None) for x in ('numpy','scipy')],
         [('numpy',True),('scipy',True)])
    loaded=w.load(manifest,members)
    test('loaded roles',sum(r['module'] in sys.modules for r in plan['modules']),48)
    test('aliases', (loaded._lib.cosine is sys.modules['wf.lib.cosine_join'],
         loaded._lib.transfer is sys.modules['wf.lib.transfer_join'],
         loaded._inputs['core'].ref.C is not loaded._lib.core,
         loaded._installed_modules['host'][0].day is loaded._lib.bands.day),(True,)*4)
    test('loaded without use',loaded.status()['state'],'NEW')
    reject('repeat load',lambda:w.load(manifest,members),w.Hold,'loader spent')
    for k in ('revoked','late','occupied','withdraw','moved'):
        world(w, loaded, k)
    for k in ('clean','late_emit','lost','pending','uncertain'):
        world(w, loaded, k, short=True)
    test('program after',digest(p.read_bytes()),'a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e')
    print('RESULT: PASS',file=out)


if __name__=='__main__':
    with (R/'v2'/'checked.txt').open('x',encoding='utf-8') as out:
        try:
            main()
        except BaseException:
            traceback.print_exc(file=out)
            raise
