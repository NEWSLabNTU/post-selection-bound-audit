"""Every program of the package parsed as Python 3.10 would, and names that 3.10 or numpy 2.2 do not have."""
import ast, re, sys
from pathlib import Path
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
late = re.compile(r'tomllib|ExceptionGroup|except\s*\*|file_digest|batched|sumprod|\bchdir\(|\.walk\(|add_note|datetime\.UTC|typing import .*Self|sys\.exception\(|case_sensitive|getLevelNamesMapping|process_cpu_count|EnumType|StrEnum|statistics\.kde|np\.(strings|trapezoid|vecdot|matvec|vecmat|astype|unique_values|cumulative_sum)')
n = 0
for p in sorted((Q / 'code').rglob('*.py')) + sorted((Q / 'rehearsal').glob('*.py')):
    t = p.read_text('utf-8')
    ast.parse(t, feature_version=(3, 10))
    for k, line in enumerate(t.splitlines(), 1):
        if late.search(line):
            print(p.name, k, line.strip()[:140])
    # nested same quotes inside an f-string would only parse from 3.12 on
    for x in ast.walk(ast.parse(t)):
        if isinstance(x, ast.JoinedStr):
            s = ast.get_source_segment(t, x) or ''
            q = s.lstrip('fFrR')[:1]
            if s.count(q) > 2 and not s.lstrip('fFrR').startswith(q * 3):
                print('f-string', p.name, x.lineno, s[:100])
    n += 1
print('files', n)
