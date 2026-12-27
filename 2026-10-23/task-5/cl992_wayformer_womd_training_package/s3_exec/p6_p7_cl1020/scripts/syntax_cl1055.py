import ast
from pathlib import Path
H = Path(__file__).resolve().parents[1]
for d in ('code/cl1055', 'code/cl1055_rehearsal'):
    for f in sorted((H / d).glob('*.py')):
        ast.parse(f.read_text(encoding='utf-8'), feature_version=(3, 9))
        print('parses', f.name)
