from pathlib import Path
import os,sys,re,json,stat,hashlib
base=Path.cwd().resolve()
desk=Path(__file__).resolve().parent
rec=desk/'records'
work=desk.parent.parent
adm=base/'cl_mainline_coord_resume_20261226/takeover'
delegation=adm/'OWNER_1308_20261226.txt'
name='ORDER_AUX_FOUR_PC_EVIDENCE_20261228'
mandate=adm/(name+'.md')
claims=adm/('CLAIMS_'+name+'.txt')
owner=adm/'records/owner_aux_matrix28.json'
mandate_hash='1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba'
claims_hash='511d4a1248c53c7bccba2e2f62b7d679d864163fa5be6b87f6c902bb6eb60f5c'
owner_hash='1acd744353c8153b761c1d742d4c60ca760dd8a7aefe7d8d1eebcbcd894df76b'
delegated='e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c'
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(prop,obs,exp):
    print(prop,'observed=',obs,'expected=',exp,flush=True)
    if obs!=exp:
        print('ADMIN HOLD',prop,flush=True)
        raise SystemExit(2)
def pinned(prop,p,h):
    st=p.lstat()
    ck(prop+' identity',p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and not (getattr(st,'st_file_attributes',0)&1024),True)
    b=p.read_bytes()
    ck(prop+' bytes',sha(b),h)
    return b
receipts=pinned('adjacent',claims,claims_hash).decode('utf-8-sig').splitlines()
ck('verdict',receipts[-1],'RESULT: PASS')
ck('reference',receipts[1],'draft sha256 after fill: '+mandate_hash)
d=pinned('order',mandate,mandate_hash).decode('utf-8-sig')
a=pinned('coordination',delegation,delegated)
o=pinned('owner',owner,owner_hash)
ck('owner reference',b'01a2ba70-318a-73c0-ba7f-b333b81d6c13' in o,True)
ck('no flags','flags: 0' in receipts,True)
print('ADMIN AD order, receipt and original two authorities match')
