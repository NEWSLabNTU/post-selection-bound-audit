"""The fixed list of deployed code files (relative to the code root).  The supervisor hashes exactly these files for the
receipt's code_manifest_sha256 (sha256sum-format lines in this order); the worker checks the binding's code table."""
import hashlib
import os

CODE_FILES = (
    'cl449/__init__.py', 'cl449/codefiles.py', 'cl449/receipt.py', 'cl449/wire.py', 'cl449/supervisor.py',
    'cl449/worker.py', 'cl449/realbind.py', 'cl449/inputs.py', 'cl449/truth.py', 'cl449/fitcore.py', 'cl449/pdiff.py', 'cl449/seal.py',
    'frozen/cl259/cl240_core.py', 'frozen/cl259/cl243_core.py', 'frozen/cl259/cl244_core.py', 'frozen/cl259/cl245_core.py',
    'frozen/cl259/cl247_core.py', 'frozen/cl259/cl248_core.py', 'frozen/cl259/cl253_core.py', 'frozen/cl259/cl259_core.py',
    'frozen/cl162v12/cl162/__init__.py', 'frozen/cl162v12/cl162/core.py', 'frozen/cl162v12/cl162/features_v1.py',
    'frozen/cl131/cl131/__init__.py', 'frozen/cl131/cl131/cache_build.py', 'frozen/cl131/cl131/common.py',
    'frozen/cl131/cl131/invariants.py', 'frozen/cl131/cl131/ledger.py', 'frozen/cl131/cl131/lw_report.py',
    'frozen/cl131/cl131/model_adapter.py', 'frozen/cl131/cl131/native_rows.py', 'frozen/cl131/cl131/predictor_quality.py',
    'frozen/cl131/cl131/scoring.py', 'frozen/cl131/cl131/semantics.py', 'frozen/cl131/cl131/speed.py',
    'frozen/wfledger/wfledger/__init__.py', 'frozen/wfledger/wfledger/adapter.py', 'frozen/wfledger/wfledger/history.py', 'frozen/wfledger/wfledger/ledger.py',
    'frozen/wfledger/wfledger/storage.py', 'frozen/scorer/ego_scorer.py', 'frozen/scorer/reference_predictors.py', 'launch/blindfit_launch.sh',
)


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
