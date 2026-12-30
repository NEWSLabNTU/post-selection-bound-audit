"""Codex. Inventory transcribed from native_ratio's A04 call sequence, plus local AST."""
import ast
from pathlib import Path
import re

p = Path(__file__).resolve().parent
ledger = [
    ('step0 and guidance', 'Get-FileHash Select-Object Get-Content Test-Path'),
    ('enumerate five authorized software folders only', 'Get-ChildItem Select-Object'),
    ('read eight software items and excerpts of three notices', 'Get-Content Where-Object Select-Object'),
    ('read order and discipline, receipt header, pin software and notices', 'Get-Content Get-FileHash ForEach-Object'),
    ('inspect three notices by line', 'Get-Content Where-Object Select-Object'),
    ('own drafts only', 'apply_patch Get-FileHash ForEach-Object Get-Date Test-Path'),
    ('records and freeze', 'New-Item Get-FileHash ForEach-Object Tee-Object'),
    ('scan and first case with console preservation', 'python Tee-Object Write-Output Get-FileHash ForEach-Object'),
    ('handoff and postcheck', 'apply_patch Get-FileHash ForEach-Object Get-Content'),
]
risk = re.compile(r'^(rm|rmdir|rd|del|erase|mv|move|remove-item|move-item|clear-content|'
                  r'set-content|stop-process|kill|ssh|scp|sftp|invoke-command|invoke-expression|'
                  r'call|system|run|popen|start-process|unlink|remove|rmtree|rename|write_text|write_bytes)$',re.I)
hazards=[]
for tag,commands in ledger:
    bad=[cmd for cmd in commands.split() if risk.fullmatch(cmd)]
    print(tag, commands, 'observed', bad, 'expected []')
    hazards+=bad
test = ast.parse((p/'test_dev.py').read_text(encoding='utf-8'))
for node in ast.walk(test):
    if isinstance(node,ast.Assign) and any(isinstance(x,ast.Name) and x.id=='PINS' for x in node.targets):
        for i,expr in enumerate(node.value.keys()):
            print('prerequisite',ast.unparse(expr),'order' if i<2 else 'context' if i<5 else 'composition 1-5')
for label,items in [
    ('guidance','research-core/SKILL.md research-analysis/SKILL.md DISPATCH_CHECK_DISCIPLINE_v4.md'),
    ('background','range_a04_28h/schema_h.py + software folder names only'),
    ('prerequisite 1-5','PLAN.tsv join_dev.py test_dev.py records/first.txt records/freeze.txt'),
    ('tool','scan_dev.py records/scan.txt'),
    ('delivery','HANDOFF.txt'),
    ('server requests','none')]:
    print(label,items)
for name in ('test_dev.py','join_dev.py','scan_dev.py'):
    tree=ast.parse((p/name).read_text(encoding='utf-8'))
    hits=[]
    for call in ast.walk(tree):
        if not isinstance(call,ast.Call):
            continue
        head=ast.unparse(call.func).split('.')[-1]
        if risk.fullmatch(head):
            hits.append((call.lineno,head))
    print('AST',name,'observed',hits,'expected',[(next(node.lineno for node in ast.walk(tree)
        if isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id=='run'),'run')]
        if name=='test_dev.py' else [])
    for line,head in hits:
        if name=='test_dev.py' and head=='run':
            print('local fixture run(cell) only. No command execution.')
        else:
            hazards.append((line,head))
print('destructive/remote',hazards,'expected []')
print('Limits: command heads by manual session transcription through handoff, no raw shell replay, no old module internals or OS.')
if hazards:
    raise ValueError('review')
