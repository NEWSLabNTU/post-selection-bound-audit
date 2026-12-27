"""Incremental local contract test. Fake dependency and child hooks. PurePosixPath only."""
import hashlib
import json
import threading
from pathlib import Path, PurePosixPath
from types import ModuleType, SimpleNamespace as NS

base = Path(__file__).resolve().parent
path=base/'synthetic.py'
raw=path.read_bytes()
if hashlib.sha256(raw).hexdigest()!='a625a7f3e7f8fb11f706319fee44e9a7a343a340a910bdd690e7882343920eaa':
    raise ValueError('test pin')
F=ModuleType('fixture')
F.__file__=str(path)
exec(compile(raw,str(path),'exec',dont_inherit=True),vars(F))
B=F.source('bindings',base/'bindings.py','6dd04a52f8e9fe031da34228ab0bc59a73c09dd7f49f2bf9d30549cdbc7db121')
H,E,S,R=F.H,F.E,F.S,F.R
keys=['synthetic-one']
pre={'checks':'pass','scope':'synthetic'}
pin=F.pin
F.pin=lambda x: R.sha(F.enc(keys)) if x=='common' else R.sha(F.enc(pre)) if x=='pre' else pin(x)
root=PurePosixPath('/tmp3/thsxw_wf/wf1206')
profile={'host':'arm-a100','mig_uuid':'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'}


class BoundPort(F.Port):
    def local_path(self,name):
        return str(root/name)
    def entry(self,service,s,*rest):
        b=self.b
        if self.h==241:
            boot=NS(station=lambda svc,spec:NS(public=b.pubs[241],service=svc))
            def exchange(station):
                g=station.service.verified_transfer_for_this_process()
                self.d['send_history.access.json']=F.enc(H.access(b.order(),241))
                self.stream(g.rx,g.tx,g.authenticated_rows,g.project_pin,g.prior_pins)
                self.d['send_history.ack.json']=F.enc(b.ack)
                self.d['send_history.transport.json']=F.enc(b.cr)
                g.tx.close()
                g.rx.close()
                self.d['send_history.done.json']=F.enc(H.private_done(b.order(),241,b.ack))
                raise SystemExit(0)
            return B.bind241(E,boot,NS(exchange_from_verified_bootstrap=exchange))(service,s)
        # Dependencies, offers, original projection CPU workload and crypto are simulated.
        def deps(svc,ctx,prior,spec):
            b.dep_calls+=1
            def prepare(ctx,stage,**kw):
                return NS(host=142,spec=s,public=b.pubs[142])
            def complete(ctx,prior,local,**kw):
                rx,tx=kw['rx'],kw['tx']
                assert ctx.config==profile and prior['compare']['comparison']['sha256']==pin('comparison')
                assert kw['prior_pins'] is None and kw['project_pin']==b.a['project_pin']
                wire=R.Pipe(rx,tx,s['expires_ns'])
                for host,k,pkt in b.packets:
                    if host==241:
                        assert wire.get(len(pkt))==pkt
                        continue
                    if k==R.ACK:
                        self.d['project.intent']=F.enc(dict(stage='project',link=s['link']))
                        index={'bindings':{'projection_sha256':pin('proj'),'window_manifest_sha256':F.pin('common')},
                               'windows':[{'key':keys[0]}]}
                        if b.fault=='stem': ctx.save('inputs',pre)
                        ref=ctx.save('common_windows',keys if b.fault!='common' else ['wrong'])
                        if b.fault=='ref': ref['path']='foreign'
                        assert ctx.read(ref)==keys
                        ctx.save('SPEED_WINDOWS',['synthetic'])
                        pref=ctx.save('inputs',pre if b.fault!='preflight' else {})
                        proj=S.projection142(index,pin('index'),kw['project_pin'],ref,pref)
                        self.d['project.ack']=F.enc(b.ack)
                        ctx.save('project142',proj)
                    wire.put(pkt)
                assert kw['persist'](b.cr) is True
                tx.close()
                rx.close()
                return b.ack
            fake=NS(channel30=NS(r=R,rx=NS(encode=F.enc)),prepare=prepare,complete=complete)
            return E.enter142(fake,svc,ctx,prior,spec)
        where=PurePosixPath('/not/a/root') if b.fault=='root' else root
        identity=dict(profile,host='other') if b.fault=='host' else profile
        return B.bind142(NS(enter142=deps),where,identity)(service,s,*rest)


F.Port=BoundPort
def one(fault):
    b=F.World(fault)
    b.dep_calls=0
    results,errors={},{}
    def work(h):
        try:
            if h=='pc':
                results[h]=B.relay_pc(H,F.J,b.order(),b)
            else:
                results[h]=H.supervise(b.order(),h,b)
        except BaseException as e:
            errors[h]=e
            b.hold(b.oid,h)
    ts=[threading.Thread(target=work,args=(h,)) for h in (241,142,'pc')]
    for t in ts:t.start()
    for t in ts:t.join(5)
    assert all(not t.is_alive() for t in ts)
    assert b.dep_calls==(0 if fault in ('root','host') else 1)
    if fault:
        assert b.stop and 'pc' not in results and 'reconciled' not in b.stores['pc']
        assert isinstance(errors[142],ValueError) and all(isinstance(x,ValueError) for x in errors.values()),errors
        assert 'receive_history.done.json' not in b.stores[142]
    else:
        assert not errors and not b.stop,errors
        assert results['pc']==b.tag and len(results)==3
        assert b.stores[142]['inputs.json']==F.enc(pre)
        assert json.loads(b.stores[142]['project142.json'])['common']['path']==str(root/'common_windows.json')
    print('ok',fault or 'through all three bindings')


if __name__=='__main__':
    assert __debug__
    for f in (None,'root','host','stem','ref','common','preflight'):one(f)
    print('SIMULATED incremental passes=1 refusals=6, zero site access')
