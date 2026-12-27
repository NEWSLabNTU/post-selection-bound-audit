from pathlib import Path
import hashlib,sys,os
p=Path(__file__).resolve()
d=p.parent
with (d/'a06display_diagnostic.txt').open('x',encoding='utf8') as f:
    def put(*x): print(*x,file=f)
    put('source: Codex tool response chunk c90984, exit_code = 0, output copied from turn, no SSH')
    put('original display output repr',"\"Get-Content: \\r\\nLine |\\r\\n   5 |  Get-Content -LiteralPath records/records/a06step0.txt -Encoding UTF8\\r\\n     |  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\\r\\n     | Cannot find path 'records/records/a06step0.txt' because it does not exist.\\r\\n\"")
    put('pre',sys.argv[1],'script',hashlib.sha256(p.read_bytes()).hexdigest())
    put('run helper',"async (name,cmd,n=2400)=>text(await tools.exec_command({cmd:\"Set-Location -LiteralPath '\"+load('g26')+\"'\\npython -IB \"+name+\".py \"+load(\"hash26\"+name+\".py\")+\"\\n$rc=$LASTEXITCODE\\n\"+(cmd||\"Get-Content -LiteralPath records/\"+name+\".txt -Encoding UTF8\")+\"\\nexit $rc\",yield_time_ms:25000,max_output_tokens:n}))")
    put('argument', 'records/a06step0', 'cmd',None)
    for line in (d/'a06step0.py').read_text('utf8').splitlines()[:10]:put(line)
    for x in (d/'records',d/'records'/'a06step0.txt',d/'a06step0.txt'):
        put('path',x,'exists',os.path.lexists(x),'size',x.stat().st_size if x.is_file() else None)
    put('post',hashlib.sha256(p.read_bytes()).hexdigest())
