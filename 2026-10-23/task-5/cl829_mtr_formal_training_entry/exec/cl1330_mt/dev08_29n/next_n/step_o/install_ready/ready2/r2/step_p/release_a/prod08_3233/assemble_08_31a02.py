"""P06_F3_31A02 only. Imported by the existing 241 holder, never a station sender."""
from pathlib import Path
from types import SimpleNamespace

from assemble_08 import DEV_BINDINGS, _rows, sources08
import support_08_c5 as s
from software_08 import canon, digest, h, load, pinned, require

CASE = 'P06_F3_31A02'
HOME = Path('/home/thsxw/cl829_mtr_scoring')
SITE = HOME / 'dev08_c5_20261231_01'
C5 = SITE / 'c5_01'
FORMAL = SITE / 'prod_formal_s08/index'
CACHE = Path('/home/thsxw/cl788/full01_20261130_s05/full/cache')
COMMON = HOME / 'site_20261225/r3/bundle_s06/candidate_01'
RETURN = 'bd589b0e8f19bf0ca796c1c85f728e518fee0203dbfabf2368e57e2bdd2b1311'
RULING = 'c292782ccef490f6b8545582eff5f46d71b8c2f4e609c2a57285e62b17c7960d'
NAMES = dict(f3_inputs='S03_INPUTS.json', a1='A1.primary/A1.json', groups='groups.json')
T = s.TARGET


def members08(contact_original, tree, *, root, real_h5, real_sha):
    """Return original release bytes with only the approved private binding replaced."""
    d = pinned(contact_original,s.OLD_CONTACT,'#12846')['deployment']
    members = {}
    for name,version in d['members'].items():
        raw = (Path(tree)/name).read_bytes()
        require(h(raw)==version,name)
        members[name] = raw
    members['mtr_binding.py'] = s.binding_member(members['mtr_binding.py'],root=root,
                                                real_h5=real_h5,real_sha=real_sha)
    return members


def ref(path, pin):
    return dict(path=str(path), sha256=digest(pin))


def c4(directory, rank_pin):
    """Originals in the private job directory. Fill only the two location slots."""
    from wfledger.storage import json_new, json_verified
    from order_gate import settled
    folder = Path(directory)
    ruling = pinned((folder/'ORDER_RULING_08_31A01.in.json').read_bytes(), RULING, '08 order')
    for role, name in [('owner_disposition','ORDER_OWNER_08_31A01.json'),
                       ('investigation','ORDER_INVESTIGATION.json')]:
        item = ruling[role]
        require(item['path'] is None, 'original parent slot')
        item['path'] = str(folder/name)
        json_verified(item['path'], item['sha256'])
    receipts = dict(RANK=ref(folder/'RANK.json',rank_pin),
                    B10=ref(folder/'B10.json',ruling['b10_sha256']))
    rank = json_verified(receipts['RANK']['path'],rank_pin)
    b10 = json_verified(receipts['B10']['path'],ruling['b10_sha256'])
    require(rank['binding']==b10['binding'] and rank['status']=='pass'
            and b10['status']=='over_line' and ruling['decision']=='include','08 order parents')
    path = folder/'ORDER_RULING_08_31A02.json'
    json_new(path,ruling)
    decision = ref(path,h(canon(ruling)+b'\n'))
    require(settled(receipts['B10'],b10,decision),'08 disposition')
    return dict(receipts=receipts,order_decision=decision)


def c5():
    e = pinned((C5/'C5_08.json').read_bytes(),RETURN,'#13031')
    require(e['seed']==T['seed'] and e['split']==T['split'] and e['plan']==s.TEXT
            and e['formal_index']==T['formal_index'] and e['checkpoint']==T['checkpoint']
            and e['upstream']==s.DEV_SOURCE and e['dev_bindings']==DEV_BINDINGS
            and type(e['registered_count']) is int and e['registered_count']==795,
            '08 independent scope')
    return e


def request(order, *, run_root, destination, backup, log, gate_ref):
    """Use only the approved 08 binding and current single-purpose unlock."""
    from mtr_binding import REAL_H5, REAL_SHA
    e = c5()
    return dict(split='dev',run_root=str(run_root),destination=str(destination),
                backup=str(backup),log=str(log),h5_path=str(REAL_H5),h5_sha256=REAL_SHA,
                unlocks={T['purpose']:ref(gate_ref['path'],gate_ref['sha256'])},
                formal=ref(FORMAL,T['formal_index']),cache=str(CACHE),
                identities_sha256=digest(e['identities_sha256']),**order,
                **{k:ref(C5/name,e['versions'][k]) for k,name in NAMES.items()})


def origins(e, rank_bytes, rank_pin, code):
    """Issuer's existing C3/C5 records. Keep these bytes inside the original channel."""
    rank = pinned(rank_bytes,rank_pin,'08 rank')
    versions = dict(e['versions'],**{k:e['files'][k][1] for k in s.FIVE})
    def origin(role,basis,**fields):
        return canon(dict(s.common(T),role=role,basis=basis,rehearsal_list=False,**fields))
    return dict(ordinal=origin('ordinal',rank_pin,cache_index=T['cache_index'],code=code,
                               reference=rank['window_set_sha256']),
                a1=origin('a1',RETURN,versions=versions,identities=e['identities_sha256']),
                groups=origin('groups',RETURN,manifest=versions['scene_manifest'],
                              groups=versions['groups'],provenance=e['provenance']),
                count=origin('count',RETURN,registered_count=e['registered_count'],
                             a1=versions['a1'],identities=e['identities_sha256']))


def prepare08(request_bytes, *, contact_bytes, contact_pin, identity, external_pins,
              decision, decision_pin, observed):
    """The independent holder supplies verified site observations and approval pins.
    Output plugs directly into released_join.enter_once, with its independent source pin.
    """
    from dev08_entry import metadata_only
    from f3_inputs import gate, canonical_json
    from wfledger.storage import file_sha
    req = pinned(request_bytes,observed['request'],'08 request')
    contact = pinned(contact_bytes,contact_pin,'08 site')
    e = c5()
    rank = req['receipts']['RANK']
    source = origins(e,Path(rank['path']).read_bytes(),rank['sha256'],contact['development']['code'])
    raw = {k:(C5/name).read_bytes() for k,name in NAMES.items()}
    shared = (COMMON/'S03_INPUTS.json').read_bytes()
    files,prov = sources08(shared,(COMMON/'dev_bindings.json').read_bytes())
    require(files==e['files'] and prov['sha256']==e['provenance'],'same common roles')
    def rows(kind):
        return _rows(Path(files[kind][0]).read_bytes(),files[kind],kind,gate)
    windows = list(rows('windows'))
    matched = {r['recording_id']:r['vehicle_day'] for r in rows('matched')}
    n,inputs = s.prior08(shared,approved_files=files,windows=windows,matched=matched,gate=gate)
    require(n==e['registered_count'] and inputs==load(raw['f3_inputs']),'08 support')
    original = SimpleNamespace(metadata_only=metadata_only,windows=windows,matched=matched,
                               gate=gate,canonical_json=canonical_json)
    raw.update(index=(FORMAL/'INDEX.json').read_bytes(),header=(FORMAL/'HEADER.json').read_bytes(),
               cache=(CACHE/'INDEX.json').read_bytes(),request=request_bytes,
               scene_manifest=Path(files['scene_manifest'][0]).read_bytes(),
               provenance=Path(prov['path']).read_bytes())
    live = dict(observed,files={k:[p,file_sha(p)] for k,(p,_) in files.items()})
    return s.prepare(contact_bytes,identity,source,external_pins,decision,decision_pin,
                     raw,live,original,contact_pin=contact_pin)
