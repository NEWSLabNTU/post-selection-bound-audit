"""Codex transcript scan. Not a global session crawler."""
from pathlib import Path
import ast,hashlib,re
home=Path(__file__).resolve().parent
# Command heads transcribed from the current dispatch only; path evidence below.
actions="""Get-FileHash Format-List Get-Content Select-Object Select-String ForEach-Object
apply_patch inventory.py
python -IB -X utf8 cl1332_mtr_nuplan_118/wf_final_synth26/pc01/inventory.py
apply_patch final_two.py
apply_patch synthetic.py
apply_patch final_two.py synthetic.py
apply_patch ACCEPTANCE.md
python -IB -X utf8 cl1332_mtr_nuplan_118/wf_final_synth26/pc01/synthetic.py
apply_patch scan26.py
python -IB -X utf8 cl1332_mtr_nuplan_118/wf_final_synth26/pc01/scan26.py"""
with (home/'records/scan.txt').open('x',encoding='utf-8') as f:
    def p(*a):print(*a,file=f)
    p('SCOPE: current local synthetic dispatch only. Source: manual transcription of Codex tool heads plus AST calls in local scripts.')
    p(actions)
    p('command findings',re.findall(r'(?i)\b(?:remove-item|move-item|del|rm|rmdir|mv|kill|stop-process|ssh|sudo|wsl|push)\b',actions),'expected []')
    for path in ['inventory.py','final_two.py','synthetic.py','scan26.py','ACCEPTANCE.md','records/inventory.txt','records/synthetic.txt']:
        raw=(home/path).read_bytes()
        p(path,hashlib.sha256(raw).hexdigest())
        if path.endswith('.py'):
            calls=[(x.lineno,ast.unparse(x.func)) for x in ast.walk(ast.parse(raw)) if isinstance(x,ast.Call)]
            p('destructive calls',[(n,s) for n,s in calls if s.split('.')[-1] in
               {'unlink','rename','system','remove','replace_file','rmtree','rmdir','kill','Popen'}],'expected []')
            p('manual review',[(n,s) for n,s in calls if s in ('exec','compile') or s.endswith('.open')])
    p('Bound texts and PC computation sources; roles and read depth in report.')
    for line in (home/'records/inventory.txt').read_text('utf-8').splitlines():
        if ' | sha | ' in line:p(line)
    p('Not scanned: shell argument strings, external modules, later delivery and gate; no remote commands.')
