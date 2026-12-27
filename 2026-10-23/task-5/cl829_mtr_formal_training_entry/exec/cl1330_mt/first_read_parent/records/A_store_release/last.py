"""Digests of the written files, and that their text is Python 3.10."""
import ast
import hashlib
from pathlib import Path
Q = Path(__file__).resolve().parents[2]
for f in ('code/store41.py', 'code/release41.py', 'rehearsal/issue41.py', *('records/A_store_release/' + x for x in (
        'kit.py', 'test_store.py', 'test_release.py', 'release41.txt', 'make_release.py', 'test_store_03.txt', 'test_release_05.txt'))):
    b = (Q / f).read_bytes()
    if f.endswith('.py'):
        ast.parse(b, feature_version=(3, 10))
    print(hashlib.sha256(b).hexdigest(), len(b), f)
