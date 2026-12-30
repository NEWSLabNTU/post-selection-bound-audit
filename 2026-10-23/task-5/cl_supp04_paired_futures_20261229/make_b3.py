"""Receive the renewed 29J scope. Preserve both old attempts and create new files only."""
import hashlib,difflib,datetime
from pathlib import Path
r=Path(__file__).resolve().parent
t=r.parent/'cl_mainline_coord_resume_20261226/takeover'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def eq(label,x,y):
    print(label,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
print(datetime.datetime.now().astimezone(),sha(Path(__file__)))
for root,stem,ref,rec in [
(t,'SIGNED_AND_DISPATCH_SUPP04_29J','c9edde327972d67b5f479399d332366f293476e56cd49ce18125847917548658','b230c8ad3ab3653148a37384c6a087b62b5b05bf74408ff0f78bd19aecde7b62'),
(r,'HANDOFF_29J_FIRST','73a7751d51847a4ebdec6c486884e8effbc1d789a974dc11e78fed4adf969d96','3eb6dd6ea95577fd12bfd70616db8062e1a319d26eef2ca98e1ab2ae0dc7599e'),
(r,'HANDOFF_29J_PENDING','942601c040920a37f11953da7a9836cf0033a570b2330d99c21544e949639802','9774267745881f9ceacf67f23141404e6628ac2fca49f7d7f1a0c4402ce7ffb3')]:
    receipt=root/('CLAIMS_'+stem+'.txt')
    eq('exists',receipt.is_file(),True)
    lines=receipt.read_text('utf8').splitlines()
    eq(stem,lines[-1],'RESULT: PASS')
    eq(stem,lines[1],'draft sha256 after fill: '+ref)
    eq(stem,sha(root/(stem+'.md')),ref)
    eq(receipt.name,sha(receipt),rec)
    for row in (root/(stem+'.md')).read_text('utf8').splitlines():
        if ' | sha | ' in row:
            code,_,name,h=row.split(' | ')
            eq(str(root.name)+' '+code+' '+name,sha(r.parent/name[3:]),h)
for name,h in [('paired_b2.py','5d96cc189d2e51233f00a86c2083eee5791f5fdc5c65820defb8655296a85e34'),('records/b2/timing.txt','c4de53a8ab9b64d20a892f24efa4fb438149eba0a8e00633df796e876235ec28')]:
    eq(name,sha(r/name),h)
for line in (r.parent/'cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv').read_text('utf8').splitlines():
    name,h=line.split()
    eq(name,sha(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'),h)
print('Step 0 passed. B2 failed on NumPy Boolean negation, new authorization changes its operand to the numeric product. No other computational change.')
for stem in ['paired','timing']:
    src,dst=[r/(stem+'_'+s+'.py') for s in ('b2','b3')]
    old=src.read_bytes()
    if stem=='paired':
        eq('location',[i for i,x in enumerate(old.splitlines(),1) if b'negative_cost=-A*cost' in x],[222])
        new=old.replace(b'negative_cost=-A*cost',b'negative_cost=-(A*cost)')
    else:
        new=old.replace(b'_b2',b'_b3').replace(b"REC/'b2/",b"REC/'b3/")
    with dst.open('xb') as w:w.write(new)
    print(''.join(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),src.name,dst.name)))
    print(dst.name,sha(dst))
(r/'records/b3').mkdir()
