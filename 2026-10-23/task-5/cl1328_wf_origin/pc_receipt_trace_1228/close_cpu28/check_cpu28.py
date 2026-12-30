"""RESOLVE_CPU28_PATH_PC_20261228. One local pass, installer as text only.
Do not import or execute any source under inspection. No paths followed from sources.
"""
import hashlib, re, sys
from pathlib import Path

here = Path(__file__).resolve().parent
root = Path.cwd()
order = root / 'cl_mainline_coord_resume_20261226/takeover/RESOLVE_CPU28_PATH_PC_20261228.md'
proof = order.with_name('CLAIMS_RESOLVE_CPU28_PATH_PC_20261228.txt')
exact = {
    'C2912':r'cl1328_keyan10\wf\cpu28\inactive28.sh',
    'C2913':r'cl1328_wf_origin\pc_receipt_trace_1228\records\prior.txt',
    'C2914':r'cl1328_wf_origin\pc_receipt_trace_1228\records\source_lines.txt',
}
control = ['604ee499ff3ab595d39c66cf93ca132c2dc32a7d503f59d2872dede9beafd450',
           '113e240311fa2431becaab1eb005ca023196de55af64ee463ed089c770994cc8']
out = (here/'records'/'static.txt').open('x', encoding='utf-8', newline='\n')
def log(*items):
    print(*items,file=out,flush=True)
def compare(name, want, got):
    ok = want == got
    log(name,'expected',want,'observed',got,'MATCH' if ok else 'STOP')
    if not ok:
        raise SystemExit(5)
def raw(p, pin, label):
    x = p.read_bytes()
    compare(label, pin, hashlib.sha256(x).hexdigest())
    return x.decode('utf-8-sig').splitlines()
doc = raw(order,control[0],'order')
rec = raw(proof,control[1],'receipt')
compare('receipt.last','RESULT: PASS',rec[-1])
compare('receipt.draft','draft sha256 after fill: '+control[0],rec[1])
claims = {}
for row in doc:
    if re.fullmatch(r'C\d+ \| sha \| T5\\.+ \| [a-f0-9]{64}',row):
        c,_,p,h = row.split(' | ')
        claims[c] = (p[3:],h)
compare('order.claim-count',15,len(claims))
compare('receipt.claim-count',15,len([x for x in rec if re.match(r'C\d+ sha ',x)]))
for c,(p,h) in claims.items():
    want = f'{c} sha {root/p} expected {h} | observed {h} | MATCH'
    compare(c+' receipt text only',1,rec.count(want))
compare('flags','flags: 0',rec[-2])
docs = {}
for c,p in exact.items():
    compare(c+' local path',p,claims[c][0])
    docs[c] = raw(root/p, claims[c][1], c)
    log(c,'lines',len(docs[c]))
log('Evidence inspection. A source line is not a runtime receipt. No payload decoded.')
# Replace long embedded strings, file identities and non-PC paths before writing excerpts.
hex64 = re.compile(r'(?<![a-zA-Z0-9])[a-fA-F0-9]{64}(?![a-zA-Z0-9])')
tokens = {}
seen = {}
for c, lines in docs.items():
    for i,line in enumerate(lines,1):
        for s in hex64.findall(line):
            token = tokens.setdefault(s.lower(),'h%03d'%(len(tokens)+1))
            seen.setdefault(token,{}).setdefault(c,[]).append(i)
def safe(x):
    x = re.sub(r'[a-zA-Z0-9+/=_-]{128,}',lambda m:'<omitted:%d chars>'%len(m[0]),x)
    x = hex64.sub(lambda m: '<'+tokens[m[0].lower()]+'>',x)
    x = re.sub(r'(?<![a-zA-Z0-9])[a-fA-F0-9]{8,63}(?![a-zA-Z0-9])','<fragment>',x)
    x = re.sub(r'/(?:home|mnt|root|data|media|srv|opt|tmp|var)/[^\s\x22\x27,;)}\]]+', '<host-path>',x)
    x = re.sub(r'[A-Za-z]:[\\/][^\s\x22\x27,;)}\]]+','<PC-path>',x)
    return x if len(x)<=900 else x[:550]+' <line shortened> '+x[-280:]
for t,items in seen.items():
    if 'C2912' in items:
        log('full-token',t,{c:items.get(c,[])[:12] for c in docs})
focus = re.compile(r'976[37]|977[12]|1041[57]|inactive28|cpu28|\.entry27|wf21|\.prepare|prepared|deploy|instal|receipt|handback|layout|tree\.zip|grant28|dispatch28|ack28|issue28|caller|bootstrap|manifest|plan\.code|entry_sha|code_sha|81 件|81件|核回|派发|签发|接收|安装|写端|回执|入口',re.I)
writer = re.compile(r'parent\.py|output\.py|operator_main\.py|supervisor\.py|reduced\.py|commit\b|\.files\b|[^\w]files[^\w]|bind_private_exit_member|verified_stage_exit|stage_private_once|archive_digest|verify_tree|private_stage|sha256\(.*code|seal.*code',re.I)
for c, lines in docs.items():
    log('---',c)
    selected = set()
    for i,x in enumerate(lines):
        if c == 'C2912' or focus.search(x) or (c=='C2914' and writer.search(x)):
            selected.add(i)
            if c != 'C2912' and focus.search(x):
                selected.update(range(max(0,i-1),min(len(lines),i+3)))
    for i in sorted(selected):
        log(c+':'+str(i+1),safe(lines[i]))
    log(c,'displayed',len(selected),'of',len(lines))
log('END. Three pinned local sources. No remote calls, installation, target execution or external lookup.')
out.close()
print('static inspection saved')
