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


# References to the accepted administrative records, not an authority or a live probe.
# No raw site output is placed in the worker. The release pins are independent.
STATIC8 = dict(kind='STATIC8_ONLY', number=12867, host='newslab-server-241',
    release='06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8',
    three='1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0',
    archive='84e84f090e53b91a885dff522db28a31123905d7545a926fdd3af7cb0945f3e7',
    request='e71a41d0580a722937fe457a60af5e02c5af38e156e304f9a84dff211eae38a1',
    stdout='5c9bfd09404a6da340b1f3215acdd96b5c85060592c9e819dea5d4e65d206940',
    reviewer='6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39',
    receipt='c55f224bcde6a590df1bd7aaf56baf62781e03ce1bb91ab3c52de85d531452de',
    contact='223b7ed0ed8fbdeb3d75be138ea6573ff5ac6e076a1fe930cf810ac5e1d34137',
    authorization=False)


def anchors(origin, sw, package, three):
    """Shared source identity only. No seed, attempt or runtime claim."""
    edition=origin.eight(package,three)
    rows=sw.anchor_4(package,three)
    need(rows=={**edition['core'],**edition['companion']}
         and edition['host']==sw.HOST==STATIC8['host']
         and sw.ROOT==edition['import_root']==origin.ROOT
         and sw.PACKAGE_PIN==STATIC8['release']==origin.RELEASE
         and sw.THREE_PIN==STATIC8['three']==origin.THREE
         and origin.ARCHIVE==STATIC8['archive'], 'static release')
    return edition


def shared(origin, sw, package, three, prior, documents, proof, *, step, attempt):
    """Verify common conditions for one of four slots, independently of worker issuance.
    The holder authenticates each build, publication and per-attempt site pin externally.
    Only the original 06 F3 entry has an adapter. No generalization of Entry4 to 07.
    """
    need(step in origin.STEPS, 'step')
    edition=anchors(origin,sw,package,three)
    py,lib=(origin.build(k,proof[k],proof[k+'_pin'],documents[k],prior) for k in ('python','h5py'))
    np=origin.load(prior,origin.PRIOR,'template')
    extension='numpy._core._multiarray_umath'
    need(digest(documents['numpy'])==origin.NUMPY_DOC==np['documents']['numpy'],'numpy source')
    gate=origin.gate(sw,documents['gate_source'],proof['publication'],proof['publication_pin'])
    site=origin.location(edition,gate,proof['site'],proof['site_pin'],
                         proof['publication_pin'],step,attempt)
    # This is the common subset only. No peer, request, scope or business authorization.
    return dict(step=step,seed=site['seed'],attempt=attempt,site=proof['site_pin'],
                release=proof['publication_pin'],host=site['host'],files=site['files'],
                versions=dict(python=py['version'],numpy='2.2.6',h5py=lib['version']),
                python=py['file'],alias=py['alias'],numpy=np['runtime']['modules']['numpy'],
                h5py=lib['entry'],native={extension:np['native'][extension],**lib['native']},
                history='UNVERIFIED',authorization=False)


def prepare(base, sw, origin, package, prior, grant, proof):
    """Both independent reviews are needed. Never derive their pins from the observed process."""
    issued=grant['issued']
    need(issued['scope']==base.SCOPE and issued['scope']['step']=='01_s06_f3','first only')
    three=grant['inputs']['three']
    docs=grant['documents']
    token=issued['issue_pin']
    common=shared(origin,sw,package,three,prior,docs,proof,step=issued['scope']['step'],attempt=token)
    admin,checked,bound=origin.prepare(base,sw,package,prior,grant,proof)
    ref=sw.load(grant['payload'])
    approved=sw.approved_4(package,three,
        (proof['publication'],proof['publication_pin']),(proof['site'],proof['site_pin']),
        docs,ref,checked,attempt=token,seed=issued['scope']['seed'])
    rt=checked['environment']['runtime']
    need(approved['bound']==bound and approved['deployment']==ref['deployment']
         and approved['reference']==issued['reference'] and approved['env_pin']==checked['env_pin']
         and {**bound['core'],**bound['companion']}==common['files']
         and all(common[k]==rt[k] for k in ('python','versions','host'))
         and all(common[k]==rt['modules'][k] for k in ('numpy','h5py'))
         and common['alias']==checked['alias'] and common['native']==checked['native'],
         'joined release')
    return admin,checked,approved


class Runtime:
    def __init__(self, adapter, software, origin, approved, keep_companion):
        self.adapter, self.software, self.origin, self.approved = adapter, software, origin, approved
        self.keep_companion = keep_companion

    def arm(self, checked, issued, *, admin, write_once, original_args, platform):
        api=platform.interpreter
        scope=issued['scope']
        rt=checked['environment']['runtime']
        token=issued['issue_pin']
        b=self.approved['bound']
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
        entry4=sw.Entry4(self.approved,checked,issued,platform,attempt=token)
        observer=entry4.witness
        need(observer.before['cl149_gate']==b['gate_source'],'published gate')
        stage=['armed']
        api.addaudithook(entry4.on_event)

        def durable(raw):
            need(stage==['armed'] and api.argv==[entry], 'receipt order')
            stage[0]='checking'
            interpreter()
            modules=api.modules
            identity=platform.identity()
            need(identity==observer.token,'same process')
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

            def stable():
                interpreter()
                need(platform.identity()==identity and api.modules is observer.table
                     and all(modules[k] is obj for k,obj in observer.seen.items())
                     and tuple(api.path)==entry4.paths and api.argv==[entry]
                     and sw._context_snapshot(entry4.keys)==entry4.fixed, 'post receipt')

            def keep(companion):
                # Entry4 has finished the nine-file identity check at this point.
                row=sw.load(companion)
                proof=row['result']
                need(stage==['checking'] and row['entry']==digest(raw)
                     and row['site']==pins['site'] and row['release']==pins['publication']
                     and row['package']==m.RELEASE and row['three']==m.THREE
                     and proof['seed']==scope['seed'] and proof['attempt']==token
                     and proof['authorization'] is False and set(proof['observed'])==set(sw.NAMES),
                     'witness')
                inner['software_q4']=dict(edition=m.RELEASE,manifest=m.MANIFEST,root=m.ROOT,
                    projections=pins,alias=checked['alias'],executable=rt['python'],
                    implementation=api.implementation.name,native=loaded,witness=proof,
                    files=observer.files,original_record_sha256=digest(raw))
                inner['software_q6']=dict(companion_sha256=digest(companion),static=dict(STATIC8))
                combined=self.adapter.encode(inner)
                stable()
                stage[0]='retaining'
                # A single callback retains the exact version receipt and its audit context.
                # The original application's entry bytes never acquire extra fields.
                echo,context=self.keep_companion(companion,combined)
                need(type(context) is bytes and context==combined,'combined readback')
                need(type(echo) is bytes and echo==companion,'companion readback')
                stable()
                stage[0]='retained'
                return echo

            def publish(buf):
                need(stage==['retained'] and buf==raw, 'publication order')
                stage[0]='publishing'
                echoed=write_once(buf)
                need(type(echoed) is bytes and echoed==buf, 'entry readback')
                stable()
                stage[0]='confirmed'
                return echoed

            return entry4.before_write(raw,keep,publish)

        def args():
            need(stage==['confirmed'], 'before durable')
            stage[0]='consumed'
            return original_args()

        return self.adapter.arm(checked,issued,admin=admin,write_once=durable,
                                original_args=args,platform=platform)
