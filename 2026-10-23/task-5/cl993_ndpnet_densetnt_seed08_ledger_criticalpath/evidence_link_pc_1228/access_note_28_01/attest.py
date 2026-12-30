from pathlib import Path
import hashlib,json,re,sys,ast
work=Path(__file__).resolve().parent
prev=work.parent
T=Path.cwd()
def sha(b):
    return hashlib.sha256(b).hexdigest()
def ck(label,actual,expected):
    print(label,'observed=',actual,'expected=',expected,flush=True)
    if actual!=expected:
        raise SystemExit(2)
def pinned(p,expected):
    b=p.read_bytes()
    ck(p.name,sha(b),expected)
    return b

root=Path(sys.argv[1])
def private_pin(title,leaf,expected):
    b=(root/leaf).read_bytes()
    ck(title+' local byte identity',sha(b)==expected,True)
    return b.decode('utf-8-sig')
doc=private_pin('private manifest','DENSE_ACK28_ACCESS.md','cdd9782f60f410f25b4a792e49927e27b28d397402e407bc16f7f21107e5004c')
raw=private_pin('private v6 receipt','CLAIMS_DENSE_ACK28_ACCESS.txt','63199ca1432e35bbd4192899d799ae12565f44e237932da437e41c18bd33e0eb')
ck('draft receipt linkage',raw.splitlines()[1]=='draft sha256 after fill: '+sha(doc.encode('utf8')),True)
ck('final result',raw.splitlines()[-1]=='RESULT: PASS',True)
ck('v6 has no flags','flags: 0' in raw.splitlines(),True)
log=(root/'records/gate_local.log').read_text(encoding='utf-8-sig').splitlines()
for line in ('tool rc=0','SUMMARY entries=82 refusals=0','SUMMARY bound=20 refusals=0','claims: 20 (deferred to executor: 0)','flags: 0','RESULT: PASS'):
    ck('gate '+line,line in log,True)
ck('static map rc',(root/'records/map28.post').read_text(encoding='utf8').splitlines()[0]=='script_plan_same=True rc=0',True)
ck('dispatch scope rc',(work/'records/access_scope.post').read_text(encoding='utf8').splitlines()[0]=='script_plan_same=True rc=0',True)
ck('dispatch coverage','25 receipt references, 21 direct hashes.' in (work/'records/access_scope.post').read_text(encoding='utf8'),True)
ck('dispatch identity','821cef9ccf7e18a8fcd12182007e765124a5a07a45deea2ee1358f322a18e990' in doc,True)
ck('dispatch receipt identity','ab5564edddad562f55525dd427c7b6568a94e6e9d6015fbb5ad4813d576e265e' in doc,True)
refs=[row.split(' | ') for row in doc.splitlines() if re.match(r'^C[0-9]+ \| ',row)]
ex={a:c for a,b,c,d in refs if b=='exec'}
ck('five exec ids',sorted(ex),sorted(['C3263','C1925','C3233','C3234','C3232']))
access=doc.split(chr(96)*3+'access\n',1)[1].split(chr(96)*3,1)[0].splitlines()
entries=[row.split(' # ',1)[0].split(' | ') for row in access]
ck('entries',len(entries),82)
ck('RUN to exec (one-to-one)',sorted((host,c) for a,host,c in entries if a=='RUN')==sorted(('241' if n=='C3263' else 'pc',path) for n,path in ex.items()),True)
ck('fixed reads ordered',[Path(c).name for a,host,c in entries if (a,host)==('READ','241') and c.endswith('ack-sent')]==[str(n)+'-ack-sent' for n in (20261006,20261007,20261008)],True)
ck('station write count',sum((a,host)==('WRITE','241') for a,host,c in entries),0)
ck('dispatch lookup named','release_lookup(tag, scope, order, request_sha)' in doc,True)
ck('no release from this list','Action: none' in doc,True)
print('DENSE241_ACK28_01 / DenseTNT-CL1330-T1-a01 / HOLD for independent release; static review passed.')
print('Order binding C3088; exact request C3263; wrapper C1925; once C3233; port C3234; receipt C3232. No rerender or new trial.')
print('Coordinator supplies an independently authenticated live dispatch with receipt after communications return; specify original custodian, exclusive short slot and log custody, 241, tag, scope, full five pins and C3088.')
print('Custodian verifies original authority, time, no revocation, no prior use or overlap. Match the four lookup parameters to independent originals. Return the authenticated dispatch digest. No self-signing or default.')
print('Future only: one foreground invocation, validate actual local and remote return and original receipt. Stop on ambiguity, first error or missing evidence. Status only. No attempts made by this check.')
