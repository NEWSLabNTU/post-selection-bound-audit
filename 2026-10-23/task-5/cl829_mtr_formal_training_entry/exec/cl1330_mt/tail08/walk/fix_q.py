from pathlib import Path
W=Path(__file__).resolve().parent
def edit(p,*pairs):
    s=p.read_text(encoding='utf-8')
    for a,b in pairs:
        assert s.count(a)==1,(p.name,s.count(a),a[:80]);s=s.replace(a,b)
    p.write_bytes(s.encode());compile(s,p.name,'exec')
if __name__=='__main__':edit(W/'cases_ocert2.py',("cmdline=b'/x/runtime/bin/python\\0-Bsu\\0code/caller.py\\0'+b'08\\0'","cmdline=b'/x/runtime/bin/python\\0-Bsu\\0code'+os.sep.encode()+b'caller.py\\0'+b'08\\0'"))
if __name__=='__main__':edit(W/'intake_walk.py',("        if isinstance(r,dict) and r['state']==final and r!=f(raw,rc):passed.append([what,'accepted with another content'])\n        elif isinstance(r,dict) and r['state']==final and what[1]!='time':passed.append([what,'accepted'])\n",
"""        # Three things carry no digest: the two clock lines and the length of an error or controller log; the lengths are shown in the result.
        free=what[1]=='time' or what[1]=='changed' and ('error_bytes' in what[2] or 'controller_bytes' in what[2]) and isinstance(r,dict) and r!=whole
        if isinstance(r,dict) and r['state']==final and not free:passed.append([what,'accepted'])
"""),("    lines=raw.decode().splitlines(True);passed=[];tried=0\n","    lines=raw.decode().splitlines(True);passed=[];tried=0;whole=f(raw,rc)\n"),
("    if isinstance(r,dict):\n        n_,p=mutants(a,rc","    if not isinstance(r,dict):print(a.decode()[:3000])\n    if isinstance(r,dict):\n        n_,p=mutants(a,rc"))
if __name__=='__main__':edit(W.parent/'intake/receive_tail.py',("return dict(at=at,state='SEALED',supplement_sha","return dict(at=at,state='SEALED',error_bytes=z['error_bytes'],supplement_sha"))
if __name__=='__main__':print('ok')
