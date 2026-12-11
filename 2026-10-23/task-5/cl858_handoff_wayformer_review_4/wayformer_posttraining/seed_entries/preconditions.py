import ast
from collections import Counter
from pathlib import Path
import re

from wfledger.ledger import Ledger
from wfledger.storage import canonical, digest, file_sha
from seed_bindings import CERTIFICATE_INDICES
from packing_gate import access_gate

from access_io import inside, pinned
from f3_inputs import require

ORDINAL_SOURCE = '2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d'


def window_set_sha256(ledger):
    # Load the exact CL807 function without importing its unrelated noise-control dependencies.
    path = Path(__file__).with_name('cl807_forward.py')
    data = path.read_bytes()
    require(digest(data) == ORDINAL_SOURCE, 'CL807 ordinal dependency changed')
    function, = [n for n in ast.parse(data).body if isinstance(n, ast.FunctionDef) and n.name == 'window_ordinals']
    ns = {}
    exec(compile(ast.Module(body=[function], type_ignores=[]), str(path), 'exec'), ns)
    return digest(canonical(list(ns['window_ordinals'](ledger.windows))))


def ledger_from(ref, role):
    ledger = Ledger(ref['path'], ref['sha256'])
    require(ledger.header['packing'] == role, 'wrong ledger role')
    return ledger


def check_preconditions(request, formal, root, scoring):
    synthetic = request['split'] == 'synthetic'
    ws = window_set_sha256(formal)
    binding = dict(seed=request['seed'], checkpoint_sha256=formal.header['model']['checkpoint_sha256'],
                   formal_sha256=formal.sha256, cache_sha256=formal.header['cache_sha256'],
                   input_window_set_sha256=ws)
    counts = Counter(a['kind'] for row in formal.windows for a in row['actions'])
    docs = {}
    for gate in ('RANK', 'B10'):
        ref = request['receipts'][gate]
        doc = pinned(ref)
        if doc.get('constructed'):
            require(synthetic and inside(ref['path'], root), 'constructed receipt outside rehearsal')
        require((doc['gate'], doc['status'], doc['scope'], doc['window_set_sha256'])
                == (gate, 'pass', 'production', ws), gate + ' membership or status differs')
        require(all(doc['binding'].get(k) == v for k, v in binding.items()), gate+' model/ledger binding differs')
        require(re.fullmatch('[0-9a-f]{64}', doc['binding']['code_sha256']), gate+' invalid code digest')
        docs[gate] = doc
    require(docs['B10']['binding'] == docs['RANK']['binding'], 'gate producer bindings differ')
    require(docs['RANK']['evidence'] == dict(counts), 'RANK action support differs')
    b10 = docs['B10']['evidence']
    require(b10['informative'] > 0 and all(re.fullmatch('[0-9a-f]{64}', b10[k]) for k in ('raw_sha256', 'order_sha256')),
            'B10 lacks informative order evidence')
    if not scoring:
        return
    cert = request['certificate']
    if not synthetic:
        require(CERTIFICATE_INDICES.get(request['seed']) == cert['sha256'], 'certificate index lacks a matching release binding')
    require(file_sha(Path(cert['path'])/'INDEX.json') == cert['sha256'], 'certificate index differs')
    f3ref = request['receipts']['F3']
    f3 = pinned(f3ref)
    require(f3['purpose'] == 'minimum_usability_gate' and f3['passed'] is True and
            f3['formal_sha256'] == formal.sha256 and f3['identities_sha256'] == request['identities_sha256'],
            'F3 pass, support or formal ledger binding differs')
    require(f3['split'] == request['split'], 'F3 split differs')
    if f3.get('constructed'):
        require(synthetic and inside(f3ref['path'], root), 'constructed F3 receipt outside rehearsal')
    p = request['packing']
    calculated = access_gate(p['path'], p['sha256'], formal.sha256, cert['sha256'], request.get('decision'))
    saved = pinned(request['receipts']['disposition'])
    require(saved == calculated and saved['status'] == 'settled', 'packing disposition differs')
    require(saved['comparison'] == 'include', 'packing excluded; owner ruling required')
