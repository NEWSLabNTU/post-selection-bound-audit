"""PC-only source assembly for review. No transport, grant or execution."""
import ast,csv,hashlib,re
from pathlib import Path
BASE=Path(__file__).resolve().parent

def material():
    code=BASE/'code'
    parts={'PACKAGE.tsv':(code/'PACKAGE.tsv').read_bytes()}
    pkg=hashlib.sha256(parts['PACKAGE.tsv']).hexdigest()
    for row in csv.DictReader(parts['PACKAGE.tsv'].decode().splitlines(),delimiter='\t'):
        name=row['file']
        assert name not in parts and re.fullmatch(r'\w+[.](py|tsv|sha256)',name)
        parts[name]=(code/name).read_bytes()
        assert hashlib.sha256(parts[name]).hexdigest()==row['sha256']
    assert len(parts)==15
    t=(BASE/'stage.template').read_text(encoding='utf8')
    assert t.count('__CODE_BYTES__')==1 and pkg in t
    return pkg,t.replace('__CODE_BYTES__',repr(parts))

def issue_text(raw,dev,ino,receipt_digest):
    # No issuance. Only for comparing bytes against a future external approval.
    pkg,_=material()
    assert type(dev)==type(ino)==int and dev>0 and ino>0
    assert hashlib.sha256(raw).hexdigest()==receipt_digest
    assert raw.endswith(b'\n') and re.fullmatch(rb'[-A-Za-z0-9_"/:,.{}]+',raw[:-1])
    t=(BASE/'issue.sh').read_text(encoding='utf8')
    return f'set -- {pkg} {receipt_digest} {dev} {ino}\n'+t.replace('__EXTERNALLY_AUTHENTICATED_CANONICAL_RELEASE__',raw[:-1].decode('ascii'))

def collect_text(receipt_digest,dev,ino,pid):
    pkg,_=material()
    assert re.fullmatch('[a-f0-9]{64}',receipt_digest)
    assert all(type(v) is int and v>0 for v in (dev,ino,pid))
    return f'set -- {pkg} {receipt_digest} {dev} {ino} {pid}\n'+(BASE/'collect.sh').read_text(encoding='utf8')
