"""Expose every changed predecessor assertion expression for independent review."""
import ast
import difflib
import hashlib
import json
from pathlib import Path

PKG=Path(__file__).resolve().parents[1];TASK=PKG.parent;OLD=TASK/'amendment03';OUT=TASK/'amendment04_checks'
FILES=['acceptance.py','matrix.py','new_acceptance.py','verify_stops.py','windows_journal.py','m5_windows.py','probe_guards.py','scope_check.py','revision03.py']
def calls(path):
    source=path.read_text(encoding='utf-8');tree=ast.parse(source);out=[]
    for node in sorted(ast.walk(tree),key=lambda x:getattr(x,'lineno',0)):
        if not isinstance(node,ast.Call) or not node.args:continue
        name=node.func.attr if isinstance(node.func,ast.Attribute) else node.func.id if isinstance(node.func,ast.Name) else ''
        if name not in ('eq','true','check','compare','stop'):continue
        out.append(dict(line=node.lineno,expression=ast.get_source_segment(source,node),ast=ast.dump(node,include_attributes=False)))
    return out

records=[]
for file in FILES:
    old,new=calls(OLD/'tests'/file),calls(PKG/'tests'/file)
    def normalized(row):return row['ast'].replace('amendment03','amendment04').replace('AMENDMENT_03','AMENDMENT_04').replace('修订 03','修订 04')
    matcher=difflib.SequenceMatcher(None,list(map(normalized,old)),list(map(normalized,new)),autojunk=False)
    changes=[]
    for tag,a,b,c,d in matcher.get_opcodes():
        if tag!='equal':changes.append(dict(kind=tag,old=old[a:b],new=new[c:d]))
    records.append(dict(file='tests/'+file,old_assertion_expressions=len(old),new_assertion_expressions=len(new),changes=changes))
(OUT/'ASSERTION_SOURCE_DIFF.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for row in records:
    for change in row['changes']:
        print(row['file'],change['kind'])
        for side in ('old','new'):
            for item in change[side]:print(side,item['line'],item['expression'])
