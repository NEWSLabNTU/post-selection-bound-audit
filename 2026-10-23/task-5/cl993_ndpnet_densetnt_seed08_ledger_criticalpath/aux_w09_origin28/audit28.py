"""Codex W09 / W12 local scan of normalized operations and two local static tools."""
import ast
from pathlib import Path
root=Path(__file__).parent
def norm(k):
    return k.casefold().split('.')[-1].rsplit('\\',1)[-1].removesuffix('.exe')
deny=set("""rm rmdir rd del erase remove-item remove-itemproperty clear-content clear-item
mv move move-item move-itemproperty rename-item ren renames rename copy-item cp xcopy robocopy
set-content out-file set-item set-acl set-executionpolicy takeown icacls stop-process kill
taskkill start-process start-job powershell pwsh cmd invoke-expression iex invoke-command
invoke-restmethod invoke-webrequest ssh scp sftp rsync curl wget git push delete deletefile
unlink rmtree remove removedirs truncate chmod chown mkdir makedirs replace open write
write_text write_bytes touch send sendall connect request urlopen geturl popen run call
check_call check_output system exec eval execv spawn startfile import_module""".split())
rows=[]
for line in (root/'records'/'operations.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    if not line or line.startswith('#'): continue
    key,role,sec,verbs,src=line.split('\t')
    rows.append(key)
    if key=='01':
        print('manual observed=',verbs.split(),'expected=functions.exec load eval typeof in V8, see helper_E.txt')
        if verbs.split()!=['functions.exec','load','eval','typeof']:raise SystemExit(2)
    hits=[op for op in verbs.split() if not (key=='01' and op in ('functions.exec','eval')) and norm(op) in deny]
    print('row',key,'observed=',hits,'expected=[]',flush=True)
    if hits:raise SystemExit(1)
print('ordered operations observed=',rows,'expected=01..15',flush=True)
if rows!=['%02d'%i for i in range(1,16)]:raise SystemExit(2)
for file in ('intake28c.py','source_links.py'):
    txt=(root/file).read_text(encoding='utf-8')
    calls=set()
    hits=[]
    for n in ast.walk(ast.parse(txt)):
        if not isinstance(n,ast.Call):continue
        fn=n.func
        name=fn.id if isinstance(fn,ast.Name) else fn.attr if isinstance(fn,ast.Attribute) else '<dynamic>'
        calls.add(name)
        if name=='replace' and isinstance(fn,ast.Attribute) and len(n.args)==2 and all(isinstance(c,ast.Constant) for c in n.args) and [a.value for a in n.args]==['\\','/']:
            print(file,n.lineno,'replace observed=two string separators expected=path text normalization only')
            continue
        if norm(name) in deny or name=='<dynamic>': hits.append((n.lineno,name))
    print(file,'direct call names observed=',sorted(calls),'expected=read/compare/format')
    print(file,'risk hits observed=',hits,'expected=[]',flush=True)
    if hits:raise SystemExit(1)
print('Scope: visible 28C normalized verbs only, two local direct-call lists. No nested script execution, server commands, archives or process trace. Manual supplements at rows 14 and 15.')
