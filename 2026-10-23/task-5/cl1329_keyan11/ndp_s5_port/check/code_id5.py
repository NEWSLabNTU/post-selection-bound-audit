"""PC only, research 11, 2026-12-22. Imports one S5 code tree and prints whether main.code() equals its code.json,
whether the compiled routine is loaded, and the interpreter versions. No data.
usage: python -I -B code_id5.py <code root>"""
import json, sys
from pathlib import Path
code = Path(sys.argv[1]).resolve()
ENTRY = 'tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
sys.path[:0] = [str(code), str(code / ENTRY)]
import numpy, torch
import main
same = main.code() == json.loads((code / 'code.json').read_bytes())
C = main.r.C
print(json.dumps(dict(root=str(code), code_json_equal=same, compiled=hasattr(C, '_ADE28'),
                      cl240=Path(C.__file__).resolve().relative_to(code).as_posix(),
                      python=sys.version.split()[0], numpy=numpy.__version__, torch=torch.__version__)))
