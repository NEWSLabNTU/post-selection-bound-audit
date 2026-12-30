"""Local acceptance for the 30D delta only. No source activation or real inputs."""
import ast
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys
from types import ModuleType


BASE = Path(__file__).resolve().parent
T5 = next(p for p in BASE.parents if p.name == 'task-5')
FILES = ['accept30d.py','release06.py','DELTA06.json','PORT06.txt','SCOPE30D.txt','PLAN30D.tsv']
allowed = [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/MANIFEST_Q2.json",
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/MODULES_Q2.sha256",
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/release06.py",
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/mount06.py",
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/p09_load06.py",
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/program_q7.py",
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/link_q5.py",
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/routes_q3.py",
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/CATALOG_Q7.json",
  "wayformer_posttraining_ports/policy31/cl1206_7b/pdiff_cuda_20261219/setB/cl449/realbind.py",
  "wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/cuda_review/REVIEW.tsv",
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/services30b.py"
]
OBSERVED = []


def check(label, got, want):
    print(label, 'observed', got, 'expected', want, flush=True)
    if got != want:
        raise AssertionError(label)


def digest(raw):
    return sha256(raw).hexdigest()


def verify(stage):
    check('input count', len(sys.argv)-1, len(FILES))
    for i, leaf in enumerate(FILES,1):
        check(stage+' '+leaf, digest((BASE/leaf).read_bytes()), sys.argv[i])


def read_software(row):
    path = row['t5']
    check('named '+path.split('/')[-1], path in allowed, True)
    buf = (T5 / path).read_bytes()
    check('pin '+path.split('/')[-1], digest(buf), row['sha256'])
    return buf


def literal(raw, name):
    values = [s.value for s in ast.parse(raw).body if isinstance(s, ast.Assign)
              and getattr(s.targets[0], 'id', None) == name]
    return ast.literal_eval(values[0])


def require(b, label):
    if not b:
        raise ValueError(label)


def split(rows):
    require(set(rows['host']['software']) == {p.split('/')[-1] for p in allowed[3:-1]},
            'host difference')
    require(list(rows['independent_only']) == ['services30b.py'], 'peer difference')
    require({k for k,v in rows['host']['software'].items() if v['use']=='comparison-bytes'}
            == {'realbind.py','REVIEW.tsv','CATALOG_Q7.json'}, 'reference scope')
    require(all(v['use'] in ('module','comparison-bytes')
                for v in rows['host']['software'].values()), 'usage')
    return True


def reject(test, why, fn):
    before = len(OBSERVED)
    try:
        fn()
    except ValueError as exc:
        check(test, str(exc), why)
    else:
        raise AssertionError(test+' not rejected')
    check(test+' before new dispatch', len(OBSERVED), before)


def delta(m):
    check('candidate', [m['member'],m['status']], [20261006,'candidate-only'])
    check('separation', split(m), True)
    host = m['host']
    programs = host['software']
    service = m['independent_only']['services30b.py']
    rows = [m['base']['SW01'],m['base']['SW02'],host['entry'],*programs.values(), service]
    check('ordered originals', [r['t5'] for r in rows] == allowed, True)
    check('exact scope', [host['entry']['use'],service['use']],
          ['original-service-only','control-observer-vault-providers-only'])
    check('identity', [m['base'][k]['number'] for k in ('SW01','SW02')],[12863,12868])
    h,p,entry,*rest = map(read_software,rows)
    check('outer entry pinned',digest(entry),sys.argv[2])
    check('CL812 reference only',digest(rest[-1]),'aa858a4fe41ef40a1b55c7a5626a749a547b819b8a76085661993b224e4b6995')
    parts = dict(zip(programs,rest[:-1]))
    hi = {name:pin for name,size,pin in json.loads(h)['modules']}
    pi = {leaf:pin for pin,leaf in (line.split() for line in p.decode('ascii').splitlines())}
    shared = {k for k,v in hi.items() if pi.get(k)==v}
    check('base no replacements', [len(hi),len(pi),len(shared)], [20,20,16])
    check('same name separate objects',sorted((hi.keys() & pi.keys())-shared),['live_q2.py'])
    check('no reissue by name', sorted((hi.keys() | pi.keys()) &
          (set(parts) | {'services30b.py','release06.py'})), [])
    check('no reissue by content',sorted((set(hi.values()) | set(pi.values())) &
          {r['sha256'] for r in rows[2:]}),[])
    check('two baseline pins',[literal(parts['link_q5.py'],k) for k in ('INDEX','PEER')],
          [digest(h),digest(p)])
    check('two prior receipts',[literal(parts['program_q7.py'],k) for k in ('HOST','PEER')],
          [m['base'][k]['receipt_sha256'] for k in ('SW01','SW02')])
    for leaf,pin in [('realbind.py','ORIGINAL'),('REVIEW.tsv','REVIEW')]:
        check('ref '+leaf,digest(parts[leaf]),literal(parts['program_q7.py'],pin))
    for leaf,pin in [('link_q5.py','LINK'),('CATALOG_Q7.json','CATALOG'),('program_q7.py','PROGRAM')]:
        check('chain '+leaf,digest(parts[leaf]),literal(parts['p09_load06.py'],pin))
    check('adapter pin',digest(parts['p09_load06.py']),literal(parts['mount06.py'],'DIGEST'))
    check('route pin',digest(parts['routes_q3.py']),literal(parts['link_q5.py'],'ROUTES'))
    extra=deepcopy(m)
    extra['host']['software']['services30b.py']=service
    reject('wrong custody','host difference',lambda: split(extra))
    altered=deepcopy(m)
    altered['host']['software']['realbind.py']['use']='module'
    reject('comparison cannot execute','reference scope',lambda: split(altered))
    return entry,parts


class Empty:
    # Only a trace at the old API. No credential issuer or permission method.
    def prepare(self):
        OBSERVED.append('prepare')

    def accept(self, value):
        check('accept sentinel',value,None)
        OBSERVED.append('accept')

    def source06(self, *, image, batch, custody, witness, lease):
        check_image('source',image)
        check('source slots',[batch,custody,witness,lease],[None]*4)
        OBSERVED.append('source')
        return self

    def deliver06(self, item, **kwargs):
        check('same instance',item is self,True)
        check('delivery passthrough',kwargs,{'entry':None})
        OBSERVED.append('deliver')

    def holder06(self, *, image, control, lease):
        check_image('holder',image)
        check('holder slots',[control,lease],[None,None])
        OBSERVED.append('holder')
        return self


def live(role):
    obj = dict.fromkeys(('runtime','installation','peer_receipt','identities','approved',
                         'actual','index','files','attest_loaded','attest_origins'))
    obj['independent'] = None if role == 'holder' else (None,None)
    obj['process'] = (None,)*4 if role in ('parent','child') else None
    return obj


def check_image(role,image):
    refs = {'program_bytes':'program_q7.py','link_bytes':'link_q5.py','catalog':'CATALOG_Q7.json',
            'route_bytes':'routes_q3.py','original_code':'realbind.py','review_bytes':'REVIEW.tsv'}
    fn = next(n for n in ast.parse(PARTS['p09_load06.py']).body
              if isinstance(n,ast.FunctionDef) and n.name=='_current')
    check(role+' map to original',sorted(image),sorted(n.arg for n in fn.args.kwonlyargs))
    check(role+' exact byte objects',all(image[k] is PARTS[v] for k,v in refs.items()),True)
    check(role+' empty runtime slots',{k:v for k,v in image.items() if k not in refs}, live(role))


def no_supply(seed):
    raise AssertionError('premature supply')


def api_for_trial(entry,parts):
    a=ModuleType('release06')
    exec(compile(entry,'release06.py','exec',dont_inherit=True),vars(a))
    actual=a._mount_module

    def intercept(raw):
        check('exact module',raw is parts['mount06.py'],True)
        mod=actual(raw)
        check('module defined',mod.__name__,'mount06')

        def mounted(data):
            check('unchanged adapter',data is parts['p09_load06.py'],True)
            return Empty()

        def branch(name, *, role, entry_bytes, image, supply):
            check('pair '+role,name,{'parent':'__main__','child':'__mp_main__'}[role])
            check('deferred supply',supply is no_supply,True)
            check('supervisor adapter',entry_bytes is parts['p09_load06.py'],True)
            check_image(role,image)
            OBSERVED.append(role)
            return None

        mod.mount,mod.supervisor_entry=mounted,branch
        return mod

    a._mount_module=intercept
    return a


def exercise(entry,parts):
    api=api_for_trial(entry,parts)
    check('same eight inputs',api.PINS=={k:digest(v) for k,v in parts.items()},True)

    def use_source(software, current):
        return api.source(software=software,live=current,batch=None,custody=None,
                          witness=None,lease=None)

    prepare,accept,deliver=use_source(parts,live('source'))
    check('no implicit action',OBSERVED,['source'])
    check('resident source',prepare.__self__ is accept.__self__ is deliver.args[0],True)
    prepare()
    accept(None)
    deliver(entry=None)
    result=api.holder(software=parts,live=live('holder'),control=None,lease=None)
    check('original object',type(result) is Empty,True)
    for name,role in [('__main__','parent'),('__mp_main__','child')]:
        api.supervisor(name,role=role,software=parts,live=live(role),supply=no_supply)
    check('routes',OBSERVED,['source','prepare','accept','deliver','holder','parent','child'])
    for k,v in parts.items():
        corrupt=parts.copy()
        corrupt[k]=v+b'!'
        reject('one changed '+k,'software origin: '+k,lambda: use_source(corrupt,live('source')))
    missing=parts.copy()
    del missing['REVIEW.tsv']
    reject('missing one ref','software set',lambda: use_source(missing,live('source')))
    reject('source channels','unexpected channels',
           lambda: use_source(parts,dict(live('source'),process=(None,)*4)))
    reject('holder peer','holder separation',
           lambda: api.holder(software=parts,live=dict(live('holder'),independent=(None,None)),
                              control=None,lease=None))
    reject('source without peer','independent handoff',
           lambda: use_source(parts,dict(live('source'),independent=None)))
    reject('parent without channel','process channels',
           lambda: api.supervisor('__main__',role='parent',software=parts,
                                  live=dict(live('parent'),process=None),supply=no_supply))
    reject('wrong child context','launch branch',
           lambda: api.supervisor('__main__',role='child',software=parts,
                                  live=live('child'),supply=no_supply))
    check('no live modules',sorted(set(sys.modules) & {'p09_load06','realbind','program_q7',
          'services30b','h5py','numpy','bounded_q','cl812_live_q2'}),[])


if __name__=='__main__':
    verify('before')
    ENTRY, PARTS = delta(json.loads((BASE/'DELTA06.json').read_bytes()))
    exercise(ENTRY, PARTS)
    verify('after')
    print('PASS 30D PC release difference and argument assembly only')
