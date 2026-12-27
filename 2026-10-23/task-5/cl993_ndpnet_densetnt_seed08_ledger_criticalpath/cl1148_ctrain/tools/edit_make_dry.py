"""make_dry06.py from make_dry05.py: two corrected files in diag/code_06."""
from pathlib import Path
H = Path(__file__).resolve().parent; b = (H / 'make_dry05.py').read_text(encoding='utf-8')
for x, y in [("new = (H / 'code_05/dense_input.py').read_text(encoding='utf-8'); d = hashlib.sha256(new.encode()).hexdigest()", "new = {n: (H / 'code_06' / n).read_text(encoding='utf-8') for n in ('dense_input.py', 'ego_arrays.py')}\nput = ''.join(f'test -e \"$C/{n}\" || cat > \"$C/{n}\" <<\\'PYEOF\\'\\n{t}PYEOF\\necho \"{hashlib.sha256(t.encode()).hexdigest()}  $C/{n}\" | sha256sum -c || exit 1\\n' for n, t in new.items())"),
             ("C=$H/diag/code_05", "C=$H/diag/code_06"), ('''test -e "$C/dense_input.py" || cat > "$C/dense_input.py" <<'PYEOF'
{new}PYEOF
echo "{d}  $C/dense_input.py" | sha256sum -c || exit 1
''', '{put}')]:
    assert b.count(x) == 1, x; b = b.replace(x, y)
(H / 'make_dry06.py').open('x', encoding='utf-8', newline='\n').write(b)
