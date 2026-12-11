import hashlib
import re
from pathlib import Path, PureWindowsPath

root = Path(__file__).resolve().parents[2]
folder = root / 'cl858_handoff_wayformer_review_4/gate_cl829_closeout'
documents = {
    'SUPPLEMENT_CL829_CPU_RECOVERY': 'd0e09547c8565ae7c51b6e66d3a0390c40fb922a0cbb60dbaa01706bc47159bf',
    'SUPPLEMENT_CL829_GPU_RUNTIME_BOUNDARY': '03f77bc4ce5387086acc9e2f72a4197f1e0737d1dc978e92013a751f50c50a80',
}
for name, expected in documents.items():
    path = folder / (name + '.md')
    raw = path.read_bytes()
    observed = hashlib.sha256(raw).hexdigest()
    receipts = []
    for receipt in sorted(folder.glob('CLAIMS_' + name + '*.txt')):
        lines = receipt.read_text(encoding='utf-8-sig').splitlines()
        if lines[-1:] == ['RESULT: PASS'] and 'draft sha256 after fill: ' + observed in lines:
            receipts.append(receipt.name)
    print('DOCUMENT', name, observed, 'expected', expected, 'PASS receipts', receipts)
    if observed != expected or len(receipts) != 1:
        raise ValueError('Received identity or adjacent receipt differs')
    claims = raw.decode('utf-8-sig').split('```claims', 1)[1].split('```', 1)[0]
    for claim in claims.strip().splitlines():
        key, kind, value, *args = [field.strip() for field in claim.split('|')]
        if kind in ('sha', 'exec', 'line'):
            source = root.joinpath(*PureWindowsPath(value).parts[1:]).resolve(strict=True)
            if not source.is_relative_to(root):
                raise ValueError('Source leaves T5')
            if kind == 'line':
                actual = source.read_text(encoding='utf-8-sig').splitlines()[int(args[0])-1]
                wanted = re.fullmatch(r'contains "(.*)"', args[1])[1]
                good = wanted in actual
            else:
                actual = hashlib.sha256(source.read_bytes()).hexdigest()
                wanted = args[0]
                good = actual == wanted
            print(key, kind, 'observed', actual, 'expected', wanted, 'MATCH' if good else 'MISMATCH')
            if not good:
                raise ValueError('Direct binding differs')
    print('STEP0 PASS', name)
