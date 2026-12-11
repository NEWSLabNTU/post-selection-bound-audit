"""CL436 supplement 12: revision 2 of two drafts (none delivered), as new files.

Why: two line ranges were imprecise (converter 75/89/91; joint 172-175 and 233-300; entry 58-59), and the four gaps at the
end of the process section are superseded by SECTION_RELEASE_GAPS.md, which adds the audited leads.
"""
import difflib
import pathlib
import sys

SRC = pathlib.Path(__file__).resolve().parent.parent / 'src'


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def sub(text, old, new):
    need(text.count(old) == 1, 'anchor %r' % old[:60])
    return text.replace(old, new)


p0 = (SRC / 'SECTION_PROCESS_ORDER.md').read_text(encoding='utf-8')
cut = p0.index('### 走查中发现、冻结之前要你定的缺口')
p = p0[:cut].rstrip('\n') + '\n\n走查与审计读出的缺口（R1–R12）见下一节。第 5–8 步的缺口是 R8。\n'
p = sub(p, '`entry.py:62-66`', '`entry.py:58-66`')
p = sub(p, '`joint_main.py:172-176` 起', '`joint_main.py:172-175` 起')
p = sub(p, '`joint_main.py:285-300`', '`joint_main.py:233-300`')
s0 = (SRC / 'PLAN_SOURCE_IDENTITY.md').read_text(encoding='utf-8')
s = sub(s0, '`convert_shards_cl250.py:79-105`', '`convert_shards_cl250.py:75, 89, 91`')

out = [(SRC / 'SECTION_PROCESS_ORDER_r2.md', p0, p), (SRC / 'PLAN_SOURCE_IDENTITY_r2.md', s0, s)]
need(not any(t.exists() for t, _, _ in out), 'output exists')
for path, old, new in out:
    with open(str(path), 'x', encoding='utf-8', newline='\n') as f:
        f.write(new)
    sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True), path.name, path.name, n=0))
