"""Research 11, CL1329. Cumulative difference of timing tree E against tree A (the CL1327 slim
tree before any distance vectorisation), for the difference review. Local files only.
Checks each baseline digest against treeA.manifest.tsv, then writes one unified diff per changed
file into <out>/DIFF_A_TO_E_01.diff and a table into <out>/DIFF_A_TO_E_01.tsv.
Usage: python -B difflist_E_01.py <T5 root> <output folder>
"""
import difflib, hashlib, sys
from pathlib import Path

T5, OUT = Path(sys.argv[1]), Path(sys.argv[2])
K = T5 / 'cl1329_keyan11/k6sim'
A02 = T5 / 'cl1324_keyan10/dense/numeric_a02_r2'
CL1327 = T5 / 'cl1327_keyan10/dense'
READER = 'cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py'
MAIN = 'cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main_candidate_CL1318.py'
CORE = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl240_core.py'
DRAWS = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/draws.py'
REFIT = 'k6r3/refit19.py'
# relative path in the tree -> (baseline file of tree A, file of tree E, step that introduced the change)
PAIRS = {
    CORE: (A02 / CORE, K / 'treeC/files_D01/cl240_core.py', 'B (CL1328 NumPy distance), C1, D2'),
    MAIN: (A02 / MAIN, K / 'treeC/files_01/main_candidate_CL1318.py', 'C2'),
    DRAWS: (A02 / DRAWS, K / 'treeC/files_D01/draws.py', 'D1'),
    REFIT: (CL1327 / REFIT, K / 'treeC/files_D01/refit19.py', 'D3'),
    READER: (A02 / READER, K / 'treeC/files_E01/reader_r2.py', 'E1'),
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


manifest = {}
for line in (K / 'treeA.manifest.tsv').read_text('utf-8').splitlines():
    digest, rest = line.split('  ', 1)
    manifest[rest.split('\t')[0]] = digest
rows, text = [], []
for rel, (old, new, step) in PAIRS.items():
    assert sha(old) == manifest[rel], rel
    a = old.read_text('utf-8').splitlines(keepends=True)
    b = new.read_text('utf-8').splitlines(keepends=True)
    d = list(difflib.unified_diff(a, b, 'A/' + rel, 'E/' + rel, n=3))
    plus = sum(1 for x in d if x.startswith('+') and not x.startswith('+++'))
    minus = sum(1 for x in d if x.startswith('-') and not x.startswith('---'))
    rows.append('\t'.join((rel, step, sha(old), sha(new), str(len(a)), str(len(b)), str(plus), str(minus))))
    text.extend(d)
OUT.mkdir(exist_ok=True)
with open(OUT / 'DIFF_A_TO_E_01.diff', 'x', encoding='utf-8', newline='\n') as f:
    f.write(''.join(text))
head = 'file\tstep\tsha256 in tree A\tsha256 in tree E\tlines A\tlines E\tadded\tremoved'
with open(OUT / 'DIFF_A_TO_E_01.tsv', 'x', encoding='utf-8', newline='\n') as f:
    f.write(head + '\n' + '\n'.join(rows) + '\n')
print(head)
print('\n'.join(rows))
print('other files of tree A in the manifest, unchanged in E:', len(manifest) - len(PAIRS))
print('new binary beside cl240_core.py in C, D, E: menu28.so, built on the timing host from cl1328_keyan10/dense/menu28.c',
      sha(T5 / 'cl1328_keyan10/dense/menu28.c'))
