"""Second set of edits of this folder's own copies."""
from pathlib import Path
from edit_lib import edit
edit('common.py',
("        if p.is_symlink() or not p.is_file() or p.suffix=='.npz' or p.name=='python3.10' or 'runtime/lib' in str(p):continue\n",
 "        if p.is_symlink() or not p.is_file() or not (p.suffix in ('.py','.sh') or p.parent.name=='bin' and p.name!='python3.10'):continue\n"),
("            if not (t.startswith(top,m.start())","            if not (t.startswith(str(W)+\"'\",m.start()) or t.startswith(top,m.start())"))
edit('compare_clean.py',("b.replace(h.name.encode()+b'\\\\\\\\',b'')","b.replace(h.name.encode()+b'/',b'')"))
print('ok')
