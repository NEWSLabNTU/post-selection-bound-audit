"""Independent software references. No I/O, importing of payloads or grant creation.
All pins in proof must be independently authorized by the external holder.
Do not use hashes from a party supplying its own runtime measurements.
"""
import hashlib
import json
import re
from pathlib import PurePosixPath as PP

HOST = 'newslab-server-241'
MANIFEST = 'ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd'
RELEASE = '06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8'
THREE = '1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0'
ARCHIVE = '84e84f090e53b91a885dff522db28a31123905d7545a926fdd3af7cb0945f3e7'
PRIOR = '4912f624582dc9d7037807b8a1127c8a2f48a5e4cf51ae9f793c7705b735dfb6'
NUMPY_DOC = 'e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5'
GATE = '/home/thsxw/cl829_mtr_scoring/p06_cl149_29q7_01/cl149_gate.py'
ROOT = '/home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01'
OLD = '/home/thsxw/cl131/formal_s20261007/code'
STEPS = {'01_s06_f3':20261006,'02_s06_score':20261006,
         '03_s07_f3':20261007,'04_s07_score':20261007}
PINS = {
    "__init__.py": "989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126",
    "common.py": "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa",
    "scoring.py": "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231",
    "cache_build.py": "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2",
    "native_rows.py": "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa",
    "ledger.py": "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5",
    "semantics.py": "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289",
    "model_adapter.py": "24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"
}
ROLE = 'SOFTWARE_ONLY_NO_DATA'


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(b):
    need(type(b) is bytes, 'bytes')
    return hashlib.sha256(b).hexdigest()


def load(raw, pin, reason):
    need(sha(raw) == pin, reason)
    def unique(pairs):
        d = dict(pairs)
        need(len(d) == len(pairs), 'duplicate')
        return d
    return json.loads(raw.decode('utf-8-sig'), object_pairs_hook=unique)


def record(path, digest):
    need(isinstance(digest,str) and re.fullmatch('[0-9a-f]{64}',digest) and digest.strip('0'), 'digest')
    return dict(path=path, real=path, sha256=digest)


def eight(release, three):
    """Uses only pre-approved release material. This cannot prove installation."""
    d = load(release, RELEASE, 'release')
    need(sha(three) == THREE == d['three_sha256'] and d['manifest_sha256'] == MANIFEST
         and d['archive_sha256'] == ARCHIVE and d['host'] == HOST and d['authorization'] is False
         and d['import_root'] == ROOT and d['package'] == ROOT+'/cl131', 'layout')
    rows = {('cl131' if n=='__init__.py' else 'cl131.'+n[:-3]):record(ROOT+'/cl131/'+n,h)
            for n,h in PINS.items()}
    core = {k:rows[k] for k in ('cl131','cl131.common','cl131.scoring')}
    need(d['core'] == core == json.loads(three.split(None,1)[1])
         and d['companion'] == {k:v for k,v in rows.items() if k not in core}, 'eight')
    return d


def template(prior, release, three):
    """Only the three source locations change. Six document roles stay empty."""
    t = load(prior, PRIOR, 'template')
    d = eight(release, three)
    for name,row in d['core'].items():
        old = t['runtime']['modules'][name]
        need(old == record(row['path'].replace(ROOT,OLD),row['sha256']), 'same edition')
        t['runtime']['modules'][name] = row
    need(t['documents']['numpy']==NUMPY_DOC and not t['deployment']
         and not t['imports']['binding'], 'unissued')
    return t


def build(role, raw, pin, original, prior):
    """Can be called once for either build, without a gate or any site evidence.
    raw is an approved projection of the original issuer document. One document
    may cover both roles. The independent reviewer authenticates the mapping.
    """
    t = load(prior,PRIOR,'template')
    d = load(raw,pin,role+' projection')
    need(role in ('python','h5py') and set(d)=={'host','origin','role','document','value'}
         and d['origin']=='INDEPENDENT_RELEASE' and d['host']==HOST and d['role']==role
         and sha(original)==d['document']!=pin and original.strip(),role+' source')
    a = d['value']
    rt = t['runtime']
    if role=='python':
        need(set(a)=={'version','file','alias'} and a['alias']==t['alias'] and a['file']==rt['python']
             and type(a['version']) is str and re.fullmatch(r'3\.10\.\d+',a['version']), 'python lock')
    else:
        need(set(a)=={'version','entry','native'} and type(a['version']) is str and a['version'].strip()
             and type(a['native']) is dict and a['native'], 'h5py build')
        root = PP(rt['python']['path']).parent.parent/'lib/python3.10/site-packages'
        need(a['entry']==record(str(root/'h5py/__init__.py'),a['entry']['sha256']), 'h5py entry')
        for name,v in a['native'].items():
            p=PP(v['path'])
            need(re.fullmatch(r'h5py(\.[a-zA-Z0-9_]+)+',name) and p.suffix=='.so'
                 and p.parent==root.joinpath(*name.split('.')[:-1])
                 and p.name.split('.')[0]==name.split('.')[-1]
                 and v==record(str(p),v['sha256']), 'h5py extension')
    return a


def gate(software, source, publication, pin):
    """One issuer record and actual published source, never a test or an observation."""
    need(pin=='87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a' and sha(source)=='04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14', "reviewed Q6 edition")
    p=load(publication,pin,'publication')
    need(p['origin']=='INDEPENDENT_CURRENT_RELEASE' and p['module']=='cl149_gate'
         and p['file']=='cl149_gate.py' and p['scope']==ROLE and p['cl131_manifest']==MANIFEST,
         'publisher')
    need(type(p['size']) is int and p['size']==len(source) and source.strip()
         and sha(source)==p['sha256']!=pin and software.top(source)==p['imports'], 'gate release')
    return record(GATE,p['sha256'])


def location(d, gate_row, site, site_pin, release_pin, step, attempt):
    """All four slots share the same release, never the same attempt.
    Mapping keys follow the original software_p.release_parts contract.
    """
    q=load(site,site_pin,'site pin')
    need(step in STEPS and re.fullmatch('[0-9a-f]{64}',attempt) and attempt.strip('0')
         and q['release']==release_pin!=site_pin and q['host']==HOST and q['scope']==ROLE
         and type(q['seed']) is int and q['seed']==STEPS[step] and q['attempt']==attempt,'site')
    need(q['files']==dict(**d['core'],**d['companion'],cl149_gate=gate_row), 'site files')
    need(q['imports_reviewed_before_entry'] is True
         and q['other_dependencies_covered_by_original_runner'] is True, 'import review')
    return q


def prepare(base, software, release, prior, grant, proof):
    """First 06 F3 only. The signed review must be independent of installation.
    The keeper supplies proof under this exact worker, scope and attempt.
    """
    i=grant['issued']
    docs=grant['documents']
    need(set(proof)=={r+s for r in ('python','h5py','publication','site') for s in ('','_pin')},
         'proof')
    need(i['scope']==base.SCOPE and i['scope']['step']=='01_s06_f3','this F3 step only')
    d=eight(release,grant['inputs']['three'])
    admin,anchor=base.fixed(grant['inputs'])
    g=gate(software,docs['gate_source'],proof['publication'],proof['publication_pin'])
    py,lib=(build(k,proof[k],proof[k+'_pin'],docs[k],prior) for k in ('python','h5py'))
    location(d,g,proof['site'],proof['site_pin'],proof['publication_pin'],i['scope']['step'],i['issue_pin'])
    checked=base.review(grant['payload'],i['reference'],docs,anchor,admin)
    env=checked['environment']
    rt=env['runtime']
    modules=rt['modules']
    t=template(prior,release,grant['inputs']['three'])
    np=base.NP
    need(sha(docs['numpy'])==NUMPY_DOC and modules['numpy']==t['runtime']['modules']['numpy']
         and checked['native']=={np:t['native'][np],**lib['native']},'native roster')
    need(rt['versions']==dict(python=py['version'],numpy='2.2.6',h5py=lib['version'])
         and rt['python']==py['file'] and checked['alias']==py['alias'] and modules['h5py']==lib['entry']
         and modules['cl149_gate']==g and not set(modules).intersection(d['companion'])
         and all(modules[k]==v for k,v in d['core'].items()), 'independent builds')
    bound=dict(gate_source=docs['gate_source'],core={**d['core'],'cl149_gate':g},
               companion=d['companion'],site=proof['site_pin'],release=proof['publication_pin'],
               seed=i['scope']['seed'],attempt=i['issue_pin'],history='UNVERIFIED',authorization=False)
    checked['independent']={k:proof[k+'_pin'] for k in ('python','h5py','publication','site')}
    return admin, checked, bound
