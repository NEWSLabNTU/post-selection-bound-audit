"""3.12 accepts f-strings that 3.10 refuses: same quote kind inside, backslash inside an expression, line break inside a single-quoted one."""
import tokenize,io,ast,sys
from pathlib import Path
T=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/tail08')
ps=[*sorted((T/'walk139').glob('*.py')),*sorted((T/'walk139/linux').glob('*.py')),*sorted((T/'b08_r2').glob('*.py')),*sorted((T/'ocert08_r3').glob('*.py')),*sorted((T/'ocert07_r3').glob('*.py'))]
for p in ps:
    s=p.read_text(encoding='utf-8');ast.parse(s,feature_version=(3,10));stack=[]
    for t in tokenize.generate_tokens(io.StringIO(s).readline):
        if t.type==tokenize.FSTRING_START:
            q=t.string.lstrip('rRfFbB')
            for o in stack:
                if q==o:print('NESTED',p.name,t.start,t.string)
            stack.append(q)
        elif t.type==tokenize.FSTRING_END:stack.pop()
        elif stack and t.type==tokenize.STRING:
            q=t.string.lstrip('rRbBuU');q=q[:3] if q[:3] in ('"""',"'''") else q[0]
            if any(q==o or (len(o)==1 and o in t.string) or (len(o)==3 and o in t.string) for o in stack) or '\\' in t.string:print('QUOTE',p.name,t.start,t.string)
        elif stack and t.type==tokenize.COMMENT:print('COMMENT',p.name,t.start)
print('files',len(ps))
