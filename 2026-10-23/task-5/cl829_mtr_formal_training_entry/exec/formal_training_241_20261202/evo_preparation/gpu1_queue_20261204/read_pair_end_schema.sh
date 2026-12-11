set -euo pipefail
/usr/bin/python3 -I -S -B - <<'CL829_END_SCHEMA'
import ast,hashlib,json
from pathlib import Path
for arm,base in (('M_X',Path('/home/thsxw/cl417_exposure/mx_s20261008/code')),('M_Y',Path('/home/thsxw/cl417_exposure/my_s20261008/code'))):
    path=base/'train_entry.py';raw=path.read_bytes();text=raw.decode();tree=ast.parse(text);lines=text.splitlines()
    functions=[]
    for node in ast.walk(tree):
        if isinstance(node,ast.FunctionDef) and node.name in ('terminal_state','_formal_end'):
            functions.append({'name':node.name,'first_line':node.lineno,'source':'\n'.join(lines[node.lineno-1:node.end_lineno])})
    print('CL829_END_SCHEMA',json.dumps({'arm':arm,'path':str(path),'sha256':hashlib.sha256(raw).hexdigest(),'functions':functions},sort_keys=True))
CL829_END_SCHEMA
