"""The fixed list of deployed code files (relative to the code root).  The supervisor hashes exactly these files for the
receipt's code_manifest_sha256 (sha256sum-format lines in this order); the worker checks the binding's code table."""
import hashlib
import os

CODE_FILES = ('cl449/__init__.py', 'cl449/codefiles.py', 'cl449/receipt.py', 'cl449/wire.py', 'cl449/supervisor.py', 'cl449/worker.py', 'cl449/realbind.py')


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def manifest(root):
    """(digest of the sha256sum-format manifest, {relpath: sha256})."""
    table = {}
    lines = []
    for rel in CODE_FILES:
        s = sha256_file(os.path.join(root, rel))
        table[rel] = s
        lines.append('%s  %s\n' % (s, rel))
    return hashlib.sha256(''.join(lines).encode('ascii')).hexdigest(), table
