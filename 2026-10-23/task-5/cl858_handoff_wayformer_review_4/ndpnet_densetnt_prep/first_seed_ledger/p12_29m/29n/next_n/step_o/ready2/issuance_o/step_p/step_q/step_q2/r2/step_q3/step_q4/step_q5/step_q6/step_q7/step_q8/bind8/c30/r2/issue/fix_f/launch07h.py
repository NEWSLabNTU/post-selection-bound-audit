from pathlib import Path
import ast,difflib,re
from hashlib import sha256
D=Path(__file__).resolve().parent
W=D.parents[3]
def h(b):return sha256(b).hexdigest()
def src(path,p):
    b=path.read_bytes()
    assert h(b)==p
    return b.decode()
def swap(s,x,y):
    assert s.count(x)==1,x
    return s.replace(x,y)
def save(path,s):
    b=s.encode()
    if path.suffix=='.py':compile(b,str(path),'exec')
    with path.open('xb') as f:f.write(b)
    assert path.read_bytes()==b
    print(path.name,h(b))
    return h(b)
def delta(old,new,a,b):
    save(D/(new+'.diff'),''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),old,new)))
    return save(W/new,b)
def change(s):
    return s.replace('29Q06','29Q07').replace('29Q_AUDIT06','29Q_AUDIT07').replace('ND06_PRIVATE','ND07_PRIVATE')
main='48b550a0d598f6cf0e2e23961c0cf6b475e2241c4e893b996926868fe610db99'
join='1d9235a25cd5eafbe03de8a7eb0509073981c3613321c4c13b481c7e500d8ed8'
src(W/'foreground07.py',main)
src(W/'join07h.py',join)
stages,kinds=ast.literal_eval(src(D/'codes07.txt','f7b58d604bd09d861f990a304df4ff41b90793ce689b8e8c73596ecd623ab555'))
a=src(W/'pack_live_e.py','03d99803b4dcbf98cfd9ae6c5211511a292011b71c3c3d713d8a6b1fdbaeddd9')
b=swap(change(a),"D.parents[1]/'foreground6_r3.py'","HERE/'foreground07.py'")
b=swap(b,'0d7983f5d63eef6ce9d90f4fd172fbe48f593d9ae239ea60bdcff66213ec8b6c',join)
b=swap(b,'bb5956f4d2e34c4aa948c7202cf991353a5afea8b7db98eff164d8f4c0f45c4e',main)
b=swap(b,"HERE/'join_live.py'","HERE/'join07h.py'")
b=swap(b,"HERE/'dispatch_live_e.ps1'","HERE/'dispatch07.ps1'")
b=swap(b,"exec /usr/bin/env -i","/usr/bin/env -i")
b=swap(b,"<<'ND_FOREGROUND_06'","<<'ND_FOREGROUND_07' &")
b=swap(b,'    print(json.dumps(result,','    _phase="serialize"\n    print(json.dumps(result,')
b=swap(b,'except BaseException:\n    raise SystemExit(1) from None',"""except BaseException as exc:
    try:
        print(failure07(exc),flush=True)
    finally:
        raise SystemExit(1) from None""")
b=b.replace('ND_FOREGROUND_06','ND_FOREGROUND_07')
b=swap(b,"+body+'ND_FOREGROUND_07\\n'","+body+'ND_FOREGROUND_07\\nchild=$!\\nif wait \"$child\"; then exit 0; else exit \"$?\"; fi\\n'")
b=swap(b,"def render(blobs,mapped,proof,registered):","def render(blobs,mapped,proof,registered,*,resource):")
b=swap(b,"    a=header(decode(blobs))","    j.bind07(*resource)\n    a=header(decode(blobs))")
b=swap(b,"        raw=render(blobs,", """        rel,pin,number=registry['resource']
        need(type(rel) is str and not Path(rel).is_absolute() and '..' not in Path(rel).parts)
        matches=[r.split(' | ') for r in md.decode('utf-8-sig').splitlines() if r.endswith(' | '+pin)]
        need(any(len(r)==4 and r[1]=='sha' and r[2].startswith('T5'+chr(92)) and T/r[2][3:]==T/rel for r in matches))
        raw=render(blobs,""")
b=swap(b,"get(top/'two_original_29q06.json'),registered)","get(top/'two_original_29q06.json'),registered,resource=(T/rel,pin,number))")
b=swap(b,'def verify(raw,parts,code):',"""STAGES="""+repr(stages)+"""
KINDS="""+repr(kinds)+"""
def read_failure(b):
    line=b.decode('ascii')
    marker,stage,kind=line.removesuffix('\\n').split(' ')
    need(marker=='ND07_FAIL' and stage in STAGES and kind in KINDS and line==f'ND07_FAIL {stage} {kind}\\n')
    return 'ND07_FAIL '+stage+' '+kind
def verify(raw,parts,code):""")
b=swap(b,"type(m['rc']) is int and m['rc']==0","type(m['rc']) is int and m['rc'] in (0,1)")
b=swap(b,"    out=parse(parts['stdout.txt'])","    if m['rc']==1:return read_failure(parts['stdout.txt'])\n    out=parse(parts['stdout.txt'])")
b=swap(b,"        verify(get(request,private['command']),parts,code)\n        print('ND_FOREGROUND_RETURNED')","        failure=verify(get(request,private['command']),parts,code)\n        print(failure or 'ND_FOREGROUND_RETURNED')")
pin=delta('pack_live_e.py','pack07.py',a,b)
a=src(W/'dispatch_live_e.ps1','78f696c30dae2c29c55ac14d3be894c30a6b88dd92cc247c961b3317620b6c10')
b=swap(swap(change(a),'pack_live_e.py','pack07.py'),'03d99803b4dcbf98cfd9ae6c5211511a292011b71c3c3d713d8a6b1fdbaeddd9',pin)
b=swap(b,"       if((Read-QStage 'after' $rcQ) -cne 'ND_FOREGROUND_RETURNED'){throw 'post'}", """       $afterQ=Read-QStage 'after' $rcQ
       if($afterQ -cne 'ND_FOREGROUND_RETURNED'){
         Confirm-QSupport
         if($afterQ -cmatch '^ND07_FAIL [a-z_]+ [a-zA-Z]+$'){Write-Output $afterQ}
         throw 'post'
       }""")
entry=delta('dispatch_live_e.ps1','dispatch07.ps1',a,b)
save(D/'public07.txt',' | '.join((entry,pin,main,'33ae51c3342e463395cd58f09188e155e08026135a3f29a9c1c7f3fe0a163672',join))+' [C8236][C8235][C8237][C8238][C8234]\n')
