"""PC-only byte transformations for review. No imports from, or execution of, the packages."""
import ast, difflib, hashlib, json
from pathlib import Path
out = Path(__file__).resolve().parent
q = out.parent
prod = q / 'fit241'
stand = q / 'cl1229_rehearsal' / 'package'
rel = 'cl449/supervisor.py'

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def emit(name, data):
    with (out / name).open('xb') as f:
        f.write(data)
    assert (out / name).read_bytes() == data
    print(name, digest(data))

def replace_once(text, a, b):
    if text.count(a) != 1:
        raise ValueError(a)
    return text.replace(a, b)

def candidate(raw):
    s = raw.decode('utf-8')
    for old,new in (
        ("""     missing); an indeterminate receipt (present but not a valid receipt) stops the launch (REFUSED); otherwise every
     unsealed residue (private pending / staging, a sealed directory without SUCCESS) is deleted unread and the deletion
     must succeed (else REFUSED).""",
         """     missing). An indeterminate receipt or a pre-existing work or seal path stops the launch (REFUSED).
     Preserve residues without reading them."""),
        ("""     then pending -> sealed/s<SYSTEM> and mode 000.  FAILED: the private pending directory is deleted unread first (must
     succeed), then the receipt is linked.""",
         """     then pending -> sealed/s<SYSTEM> and mode 000. On failure leave the current work directory untouched."""),
        ("""def _remove_unread(path):
    # CL1206 retain all residue and stop
    return not os.path.lexists(path)


""", ""),
        ("if not _remove_unread(path):", "if os.path.lexists(path):"),
        ("            _remove_unread(os.path.join(priv, 'pending_s%d' % system))\n", ""),
        ("        _remove_unread(pending)\n", ""),
        ("        out.update(status='FAILED', h5=None, counts=None, fb=None, nf=None, m=None, handoff=None)",
         """        out.update(status='FAILED', h5=None, counts=None, fb=None, nf=state.get('failed_nf'), m=None, handoff=None)"""),
        ("""        if not _remove_unread(pending):
            raise RuntimeError('residue')""",
         """        # The current pending directory is ours. Use only the validated worker record.
        state['failed_nf'] = rec['nonfinite'] if rec is not None else None"""),
        ("out.update(status='FAILED', nf=rec['nonfinite'] if rec else None, utc=_slot(t0, delay, period, k))",
         "out.update(status='FAILED', nf=state['failed_nf'], utc=_slot(t0, delay, period, k))"),
    ):
        s = replace_once(s,old,new)
    ast.parse(s)
    return s.encode('utf-8')

def manifest(table, order):
    return ''.join('%s  %s\n' % (table[k], k) for k in order).encode('ascii')

report = {}
for name,root in [('production',prod),('standin',stand)]:
    code = root / 'code'
    src = (code / rel).read_bytes()
    target = candidate(src)
    order = ast.literal_eval(next(n.value for n in ast.parse((code / 'cl449/codefiles.py').read_bytes()).body
                                  if isinstance(n,ast.Assign) and n.targets[0].id=='CODE_FILES'))
    old = {k:digest((code / k).read_bytes()) for k in order}
    new = dict(old)
    new[rel] = digest(target)
    assert len(old)==len(order)==43
    before,after = [digest(manifest(t,order)) for t in (old,new)]
    row = dict(base=str(root), supervisor_before=old[rel], supervisor_proposed=new[rel],
               manifest_before=before, manifest_proposed=after, changed_entry=rel,
               order=list(order), unchanged_entries=42)
    if name=='production':
        assert old[rel]=='256a25eec8ae0dc0b7b1a6026f3fe68ee038fcdd06dd0450a29a9ce3cfdc5476'
        systems=json.loads((root/'sign.json').read_bytes())['systems']
        row['binding_digest_projection']={}
        for seed,info in systems.items():
            raw=(root/(seed+'.json')).read_bytes()
            assert digest(raw)==info['binding'] and info['manifest']==before and json.loads(raw)['code']==old
            # Stream a one-field digest projection. Do not emit or construct a replacement binding or authority.
            marker=('"'+rel+'":"').encode()
            assert raw.count(marker)==1
            i=raw.index(marker)+len(marker)
            assert raw[i:i+64]==old[rel].encode()
            h=hashlib.sha256(raw[:i])
            h.update(new[rel].encode())
            h.update(raw[i+64:])
            row['binding_digest_projection'][seed]=dict(before=info['binding'],supervisor_substitution_only=h.hexdigest())
        emit('supervisor.py',target)
    else:
        files=json.loads((root/'files.json').read_bytes())
        assert all(files['code/'+k]==v for k,v in old.items())
        assert before==json.loads((root/'platform.json').read_bytes())['manifest']
        assert before==json.loads((root.parent/'result.json').read_bytes())['manifest']
    diff=difflib.unified_diff(src.decode().splitlines(True),target.decode().splitlines(True),
                              fromfile='a/'+rel,tofile='b/'+rel)
    emit(name+'.diff',''.join(diff).encode())
    emit(name+'.manifest.sha256',manifest(new,order))
    print(name,old[rel],new[rel],before,after)
    report[name]=row
emit('impact.json',(json.dumps(report,indent=2)+'\n').encode())
