# Only in the original operator's authenticated PowerShell scope at actual handover.
# A23ExclusiveHandover is the reference of that received event, never a grant.
# No host, payload, executable, output location or alternate attempt is selectable.
$ErrorActionPreference='Stop'
try {
    if ($args.Count -ne 0 -or $A23ExclusiveHandover -isnot [string] -or
        $A23ExclusiveHandover -cnotmatch '\A[0-9a-f]{64}\z') { throw 'HOLD' }
    if ($PWD.Path -cne 'D:\Codex\2026-10-23\task-5') { throw 'HOLD' }
    $first=Get-Command python | Select-Object -First 1
    if ($first.CommandType -ne 'Application') { throw 'HOLD' }
    $exe=$first.Source
    if ((Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash.ToLowerInvariant() -cne '07c96337729e3c4c986e8f5660a97cb475c4c04842606be2654b37892af57de9') { throw 'HOLD' }
    $boot=@"
from hashlib import sha256
from pathlib import Path
import sys,json
def receive_one():
    if len(sys.argv)!=1:
        raise ValueError()
    src=Path('D:/Codex/2026-10-23/task-5/cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/step_q7/step_30b/step_30d/host/host30.py')
    image=src.read_bytes()
    if sha256(image).hexdigest()!='a504a5c10c7b838be838994bca4e8080d553eb01213cc8b845dc8903ceb07839':
        raise ValueError()
    ref=sys.stdin.buffer.read(67)
    if len(ref) not in (65,66) or ref[64:] not in (b'\n',b'\r\n'):
        raise ValueError()
    g=dict(__name__='a23_original_operator',__file__=str(src),__a23_session__=ref[:64].decode('ascii'))
    exec(compile(image,str(src),'exec',dont_inherit=True),g)
    verdict,events,available=g['once']()
    if verdict!='RESTRICTED_WIRE_ONLY' or type(available) is not bool or events[2:]!=(0,0):
        raise ValueError()
    return json.dumps([verdict,events,available],ensure_ascii=True,separators=(',',':'))
try:
    line=receive_one()
except BaseException:
    print('HOLD')
    sys.exit(41)
print(line)
"@
    $A23ExclusiveHandover | & $exe -IB -X utf8 -c $boot
    $rc=$LASTEXITCODE
    exit $rc
} catch {
    Write-Output 'HOLD'
    exit 41
}
