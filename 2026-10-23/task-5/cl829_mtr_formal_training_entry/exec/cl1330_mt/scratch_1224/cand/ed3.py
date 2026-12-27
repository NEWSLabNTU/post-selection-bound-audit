import sys
from pathlib import Path
p = Path(sys.argv[1]) / 'read_mtr.py'; t = p.read_text('utf-8')
def one(a, b):
    global t
    assert t.count(a) == 1, a
    t = t.replace(a, b)
one("import numpy as np\n", "import os\n\nimport numpy as np\n")
one("def windows(", '''def outside(doc, seed):
    """No ledger and no input may lie at, below or above a closed place; said before anything is opened."""
    real = lambda x: os.path.normcase(os.path.realpath(x))
    asked = [doc['ledgers'][str(seed)][a]['root'] for a in ('F', 'O', 'C', 'O_CERT')] + [doc['inputs']['npz_root']] + [x['path'] for x in doc['inputs'].values() if isinstance(x, dict)]
    for shut in map(real, doc['labels'].get('closed', [])):
        for x in map(real, asked):
            if x == shut or x.startswith(shut + os.sep) or shut.startswith(x + os.sep):
                raise labels41.Called('label_source_in_a_label_free_run')


def windows(''')
one("    labels41.close(doc['labels'].get('closed', []))\n", "    outside(doc, seed)\n    labels41.close(doc['labels'].get('closed', []))\n")
p.write_text(t, 'utf-8', newline='\n')
print('ok')
