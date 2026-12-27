"""PC-only source assembly for review. No transport, grant or execution."""
import csv,hashlib,re,json,sys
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

def verify_chain(chain):
    if sys.flags.optimize:raise RuntimeError('require assertions')
    raw=(BASE/'CHAIN.tsv').read_bytes()
    assert hashlib.sha256(raw).hexdigest()==chain
    for row in csv.DictReader(raw.decode().splitlines(),delimiter='\t'):
        assert hashlib.sha256((BASE/row['file']).read_bytes()).hexdigest()==row['sha256']
    assert (BASE/'stage.sh').read_bytes()==material()[1].encode('utf8')

def issue_text(raw,dev,ino,receipt_digest,chain):
    verify_chain(chain)
    pkg,_=material()
    assert type(dev)==type(ino)==int and dev>0 and ino>0
    assert hashlib.sha256(raw).hexdigest()==receipt_digest
    rec=json.loads(raw)
    assert rec['chain_sha256']==chain and rec['package']==pkg
    assert raw==(json.dumps(rec,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
    assert raw.endswith(b'\n') and re.fullmatch(rb'[-A-Za-z0-9_"/:,.{}]+',raw[:-1])
    t=(BASE/'issue.sh').read_text(encoding='utf8')
    return f'set -- {pkg} {receipt_digest} {dev} {ino} {chain}\n'+t.replace('__EXTERNALLY_AUTHENTICATED_CANONICAL_RELEASE__',raw[:-1].decode('ascii'))

def collect_text(receipt_digest,dev,ino,pid,chain):
    verify_chain(chain)
    pkg,_=material()
    assert re.fullmatch('[a-f0-9]{64}',receipt_digest)
    assert all(type(v) is int and v>0 for v in (dev,ino,pid))
    return f'set -- {pkg} {receipt_digest} {dev} {ino} {pid} {chain}\n'+(BASE/'collect.sh').read_text(encoding='utf8')
