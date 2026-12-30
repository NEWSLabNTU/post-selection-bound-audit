"""Attach to the approved original interpreter. Never import the target here."""
import hashlib
import json
from importlib.machinery import ExtensionFileLoader
from pathlib import PurePosixPath as PP
from types import ModuleType


def need(ok, why):
    if not ok:
        raise ValueError(why)


def digest(b):
    return hashlib.sha256(b).hexdigest()


class Runtime:
    def __init__(self, adapter, software, origin, bound):
        self.adapter, self.software, self.origin, self.bound = adapter, software, origin, bound

    def arm(self, checked, issued, *, admin, write_once, original_args, platform):
        api=platform.interpreter
        scope=issued['scope']
        rt=checked['environment']['runtime']
        token=issued['issue_pin']
        b=self.bound
        sw=self.software
        m=self.origin
        pins=checked['independent']
        need(scope['step']=='01_s06_f3' and b['seed']==scope['seed']==20261006
             and b['attempt']==token and b['site']==pins['site'] and b['release']==pins['publication']
             and b['history']=='UNVERIFIED' and b['authorization'] is False, 'independent attempt')
        need(set(b['core'])==set(sw.CORE)|{'cl149_gate'} and set(b['companion'])==set(sw.CHILD)
             and all(rt['modules'][k]==v for k,v in b['core'].items())
             and not set(b['companion']).intersection(rt['modules']), 'split')
        entry=rt['modules']['scoring_entries']['path']
        bundle=str(PP(entry).parent)
        prefix=[bundle,bundle,str(PP(m.GATE).parent),m.ROOT]
        def interpreter():
            need(api.implementation.name=='cpython'
                 and tuple(api.version_info[:3])==tuple(map(int,rt['versions']['python'].split('.')))
                 and platform.real(checked['alias'])==platform.real(rt['python']['path'])==rt['python']['path'],
                 'python alias')
            need(api.path[:4]==prefix and all(x.rstrip('/')!=m.OLD for x in api.path)
                 and api.path.count(m.ROOT)==1, 'approved search')
        interpreter()
        observer=sw.LoadWitness(b,platform,token)
        need(observer.before['cl149_gate']==b['gate_source'],'published gate')
        stage=['armed']
        def event(kind, args):
            if kind=='exec' and stage[0]=='armed':
                observer.observe(args[0])
        api.addaudithook(event)

        def durable(raw):
            need(stage==['armed'] and api.argv==[entry], 'receipt order')
            interpreter()
            modules=api.modules
            proof=observer.finish(token)
            need(proof['seed']==scope['seed'] and proof['attempt']==token and proof['authorization'] is False
                 and set(proof['observed'])==set(sw.NAMES), 'witness')
            identity=platform.identity()
            need(identity==observer.token, 'same process')
            loaded={}
            for k,v in checked['native'].items():
                obj=modules.get(k)
                loader=getattr(obj,'__loader__',None)
                need(type(obj) is ModuleType and isinstance(loader,ExtensionFileLoader)
                     and obj.__spec__.loader is loader and loader.name==k and
                     obj.__spec__.origin==obj.__file__==loader.path==v['real']==v['path']
                     and platform.real(v['path'])==v['path']
                     and digest(platform.source(v['path']))==v['sha256'], 'native object')
                loaded[k]=dict(v)
            inner=json.loads(raw)
            need(inner['attempt']==issued and inner['versions']==rt['versions']
                 and inner['pid']==identity[0] and inner['parent']==identity[1]
                 and inner['env_pin']==checked['env_pin'] and inner['authorization'] is False,'inner')
            inner['software_q4']=dict(edition=m.RELEASE, manifest=m.MANIFEST, root=m.ROOT,
                projections=pins, alias=checked['alias'], executable=rt['python'],
                implementation=api.implementation.name, native=loaded, witness=proof,
                files=observer.files, original_record_sha256=digest(raw))
            combined=self.adapter.encode(inner)
            stage[0]='publishing'
            need(write_once(combined)==combined, 'combined readback')
            interpreter()
            need(platform.identity()==identity and api.modules is observer.table
                 and all(modules[k] is obj for k,obj in observer.seen.items()), 'post receipt')
            stage[0]='confirmed'
            # Only the outer combined record goes to the keeper. Preserve the inner callback ABI.
            return raw

        def args():
            need(stage==['confirmed'], 'before durable')
            stage[0]='consumed'
            return original_args()

        return self.adapter.arm(checked,issued,admin=admin,write_once=durable,
                                original_args=args,platform=platform)
