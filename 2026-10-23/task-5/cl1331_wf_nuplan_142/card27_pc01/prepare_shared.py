"""Verify the shared-read decision. Create only local, separately named files."""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout,redirect_stderr
from difflib import unified_diff
import json,traceback
D=Path(__file__).resolve().parent
ROOT=D.parents[1]
T=ROOT/'cl_mainline_coord_resume_20261226/takeover'
DOC=T/'RESOLVE_CARD27_PC_142_B_20261227.md'
def digest(b):return sha256(b).hexdigest()
def eq(k,x,y):
    print(k,'observed',repr(x),'expected',repr(y),flush=True)
    if x!=y:raise ValueError(k)
def read(path,expected):
    b=path.read_bytes()
    eq(str(path.relative_to(ROOT)),digest(b),expected)
    return b
def emit(name,b):
    with (D/name).open('xb') as f:f.write(b)
    read(D/name,digest(b))
def change(name,old,new,changes,diff):
    b=old
    for source,target in changes:
        eq('unique position '+source.decode(),b.count(source),1)
        b=b.replace(source,target)
    emit(new,b)
    emit(diff,''.join(unified_diff(old.decode().splitlines(True),b.decode().splitlines(True),fromfile=name,tofile=new)).encode())
def main():
    claim=read(T/('CLAIMS_'+DOC.stem+'.txt'),'4c37f49fac3840524480532ab07879d962861ccca9c9351c82f140c906bc7c37')
    body=read(DOC,'055daaa87b6e4320735ba32b88a01c6659049dd3465a01d6d56c170bc64675a1')
    eq('filled',claim.decode().splitlines()[1],'draft sha256 after fill: '+digest(body))
    eq('final',claim.decode().splitlines()[-1],'RESULT: PASS')
    pins={}
    for line in body.decode().splitlines():
        if ' | sha | ' in line:
            k,kind,path,h=line.split(' | ')
            pins[k]=read(ROOT/path[3:],h)
    eq('source count',len(pins),16)
    eq('local stop owner',json.loads(pins['C2037'])['thread'],'01a26fb5-7104-7da0-8102-6bb476b7b4fa')
    print('Verbatim original read error')
    print(pins['C2035'].decode(),end='')
    print('End original read error')
    eq('earlier read line',pins['C2036'].splitlines()[36],b'    foreach ($original in [IO.File]::ReadLines($roll,$utf)) {')
    opening=b"""    $sharedFile=[IO.File]::Open($roll,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite)
    $sharedReader=[IO.StreamReader]::new($sharedFile,$utf)
    try {
    while ($lineNumber -lt 17832 -and $null -ne ($original=$sharedReader.ReadLine())) {"""
    end=b"    Confirm-ScanValue 'same range and ordered calls 17672..17832'"
    change('syntax142.ps1',pins['C2036'],'syntax_shared.ps1',[
        (b"'scan_fixed.txt'",b"'scan_shared.txt'"),
        (pins['C2036'].splitlines()[36],opening),
        (end,b'    } finally { $sharedReader.Dispose() }\n'+end)],'shared_read.diff')
    old=read(D/'prior_fixed.py','db92efa36345851c8693df0518d05a4f065eca6658980bda116f1ed321322efa')
    change('prior_fixed.py',old,'prior_shared.py',[(b'records/scan_fixed.txt',b'records/scan_shared.txt')],'shared_prior.diff')
    print('PASS PC disposition and read-path preparation only')
if __name__=='__main__':
    with (D/'records/shared_source.txt').open('x',encoding='utf8') as out,redirect_stdout(out),redirect_stderr(out):
        try:main()
        except Exception:
            traceback.print_exc()
            raise
