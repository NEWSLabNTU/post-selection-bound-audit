"""Only PC source bytes. No deployment, unseal, receipt, data, service or permit."""
from pathlib import Path
import hashlib,difflib,zipfile
P=Path(__file__).resolve().parent
z=P.parent/'first22_r2/COLD.zip'
def need(x):
    if not x:raise ValueError('revision base')
def H(b):return hashlib.sha256(b).hexdigest()
need(H(z.read_bytes())=='7bb54e976aeafb17fc8869d349c752fefcd537884431463710f959287e3b02bb')
with zipfile.ZipFile(z) as f:
    src=f.read('code/apply_session.py')
need(H(src)=='c343e3ff3388d2f1b60d226e2bdd268ed59beba36879d3d41843237f79064d81')
original=src.decode()
s=original
def change(a,b):
    global s
    need(s.count(a)==1)
    s=s.replace(a,b)
change('import phase\n','''import phase
import json, hashlib

# Single fresh child. The service retains the independent durable consumption lock.
_spent=False
_live=None
def _unique(pairs):
    need(len(dict(pairs))==len(pairs))
    return dict(pairs)
''')
change('def consume(authority,ctx,ih,ph):','''def consume(authority,ctx,ih,ph):
    global _live,_spent
    need(not _spent and _live is None and not phase.STARTED)
    _spent=True''')
change("    return hex64(token.durable_receipt_sha256)",'''    receipt=hex64(token.durable_receipt_sha256)
    _live=(authority,ctx,receipt,ih,ph)
    return receipt''')
change('def checked_fits(ctx,authority,token):','''def checked_fits(ctx,authority,token):
    global _live
    cap,_live=_live,None
    need(cap is not None and cap[0] is authority and cap[1] is ctx and cap[2]==token and phase.STARTED)
    need(ctx.output(ctx.root/'apply.access.json')==
         dict(inventory=cap[3],permit=cap[4],phase='apply',grant=token))''')
change("        used.add(launch)",'''        need(launch==f'wf{seed}_a01' and set(pin['public'])==set(pin['blob'])=={'sha256'})
        used.add(launch)''')
change("""        need(authority.verified_first_success(**query).locked_and_archived_for==query)
        obj=ctx.read(pin['public'])""","""        witness=authority.verified_first_success(**query)
        need(witness.locked_and_archived_for==query)
        raw=witness.public_bytes
        need(type(raw) is bytes and hashlib.sha256(raw).hexdigest()==query['receipt'])
        obj=json.loads(raw,object_pairs_hook=_unique)
        need(type(obj) is dict and callable(witness.take_handoff_once))""")
change("        fits[seed]=(MappingProxyType(obj),pin['blob'])","        fits[seed]=(MappingProxyType(obj),MappingProxyType(query),witness.take_handoff_once)")
change("""        receipt,pin=self.fits.pop(seed)
        blob=self.ctx.file(pin).read_bytes()
        # handoff.load rehashes the actual bytes consumed.""","""        receipt,query,take_once=self.fits.pop(seed)
        need(type(seed) is int and seed==query['system']==receipt['system'])
        # Only the trusted source can consume this one-use, grant-bound capability.
        blob=take_once(**query)
        need(type(blob) is bytes and hashlib.sha256(blob).hexdigest()==query['handoff']==receipt['handoff_sha256'])
        # Unchanged bridge passes this very object to handoff.load for recheck and decoding.""")
compile(s,'apply_session.py','exec')
diff=''.join(difflib.unified_diff(original.splitlines(True),s.splitlines(True),'r5/apply_session.py','candidate/apply_session.py'))
for n,b in [('apply_session.py',s.encode()),('buffer.diff',diff.encode())]:
    with (P/n).open('xb') as f:f.write(b)
    need((P/n).read_bytes()==b)
    print(n,H(b))
