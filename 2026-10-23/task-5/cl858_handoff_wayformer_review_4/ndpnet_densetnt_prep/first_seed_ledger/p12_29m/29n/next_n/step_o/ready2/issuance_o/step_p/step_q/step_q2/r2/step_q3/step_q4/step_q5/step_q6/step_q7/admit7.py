"""29Q7. Protected custodian only. No filesystem, log lookup, transport or issuance.
Use the externally authenticated immutable inputs and modules under original locks.
Return values are private and must not be serialized. No credentials on argv."""
import ast,re
from hashlib import sha256
from pathlib import PurePosixPath
PARENT='25388e06669a5d84ef07cfba561617f8709fddd9a3a433f4f1178def9cb39da4'
WRITER='0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8'
EXPORT='d2aed61ded65a3c049f61ce308f63765acb5240e6a1519f0c5286264280f273b'
ORDINARY='1581c9a5015e3d4c0f38f6cecb8492b79c13ee42ae4854b4b397fdd93ece9b30'
BASE={'native':'roster','cache':'cache_sha','features':'features_sha'}
SEEDS=('20261006','20261007','20261008')
def need(ok,key):
    if not ok:raise ValueError(key)
def h(b):return sha256(b).hexdigest()
def fixed(parent,writer,export):
    need(tuple(map(h,(parent,writer,export)))==(PARENT,WRITER,EXPORT),'versions')
    node,=[n.value for n in ast.parse(parent).body if isinstance(n,ast.Assign)
           and getattr(n.targets[0],'id',None)=='INPUTS']
    original=ast.literal_eval(node)
    native,=re.findall(r"assert sha\(args.inputs/'windows.jsonl'\)=='([0-9a-f]{64})'",writer.decode())
    facts,=re.findall(r"check\('config',sha\(M/'FACTS.tsv'\),'([0-9a-f]{64})'\)",export.decode())
    need(original['roster']==native and PurePosixPath(original['cache']).suffix=='.jsonl','full-input')
    return original,facts
def base(original,reference,listed):
    for role,key in BASE.items():
        file=listed['files'][role]
        need(file['path']==reference['INPUTS'][role]==original[role] and
             file['sha256']==reference['INPUTS'][key]==original[key],role)
def coverage(J,original,facts,reference,locks,listed,epoch):
    need(type(epoch) is str and epoch and listed['epoch']==epoch and listed['request_sha']==J.REQUEST,'epoch')
    need(set(listed['files'])==set(listed['proofs'])==set(J.ROLES) and len(J.ROLES)==9,'inventory')
    base(original,reference,listed)
    need(facts==locks['scripts']['FACTS.tsv'],'facts-table')
    for r in J.ROLES:
        f=listed['files'][r]
        p=listed['proofs'][r]
        need(p['epoch']==epoch and J.pin(f['sha256']) and f['sha256']==p['sha256']
             and p['isolated_no_label'] is True and J.absolute(f['path']),'whole')
        if r.startswith('manifest/'):
            s=r.split('/')[1]
            need(s in SEEDS and f['sha256']==locks[s]['manifest'],'manifest')
            nested={'source':facts,'receipt':locks[s]['receipt'],'readback':locks[s]['readback']}
        else:
            nested={}
        need(set(p['embedded'])==set(nested),'nested')
        for k,pin in nested.items():
            e=p['embedded'][k]
            need(J.pin(pin) and e['sha256']==pin and e['isolated_no_label'] is True,'embedded')
def evidence(R,N,H,J,*,parent,writer,export,ref_blob,landing_blob,landing_pin,reference,locks,listed,parents,epoch):
    original,facts=fixed(parent,writer,export)
    coverage(J,original,facts,reference,locks,listed,epoch)
    # H.project checks all three manifest and payload relations against the
    # administratively bound pair before using H.held_stat on these same handles.
    return R.evidence(N,H,J,ref_blob=ref_blob,landing_blob=landing_blob,landing_pin=landing_pin,
        reference=reference,locks=locks,listed=listed,parents=parents,epoch=epoch)
def original_sizes(K,loader,authenticated_originals):
    # Independent original publisher's attestation mapping, never the package under test.
    pins=K.originals(loader)
    need(set(authenticated_originals)==set(pins)=={'reference_n.py','landing_pin.py'},'original-pair')
    sizes={}
    for n in pins:
        pin,size=authenticated_originals[n]
        need(pin==pins[n] and type(size) is int and size>0,'original-field')
        sizes[n]=size
    return sizes
def received(validator,request,parts,expected,code):
    # Only the original validated stdout supplies the returned map.
    need(h(request)==validator.REQUEST and h(expected)==validator.REPLY,'install-version')
    validator.post(request,parts,validator.parse(expected),code)
    return validator.parse(parts['stdout.txt'])['files']
def mapping(support_validator,side_validator,*,support,side,ordinary):
    need(h(ordinary)==ORDINARY,'independent-table')
    support_map=received(support_validator,**support)
    side_map=received(side_validator,**side)
    rows=[r.split('\t') for r in ordinary.decode('utf-8-sig').splitlines()[1:]]
    pins={n:pin for lane,n,_,pin in rows if lane=='side'}
    need(len(support_map)==9 and len(pins)==3 and side_map==pins,'installation')
    return support_map,side_map
