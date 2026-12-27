"""Original-domain candidate paths from administrative records, never a live attestation."""
import csv,hashlib
from pathlib import Path

PIN='97e8dd6e139f1a577563748c574a43c05e8e16981edfefaf6acd8d834151d585'
def original(pin):
    raw=Path(__file__).with_name('ORIGINAL241.tsv').read_bytes()
    if hashlib.sha256(raw).hexdigest()!=PIN:raise ValueError('manifest')
    rows=list(csv.DictReader(raw.decode().splitlines(),delimiter='\t'))
    row,=[r for r in rows if r['seed']==pin['seed']]
    if row['run_identity']!=pin['run_identity'] or row['checkpoint_sha256']!=pin['checkpoint_sha256']:
        raise ValueError('binding')
    if row['sidecar']!=row['checkpoint']+'.tensor_digests.json':raise ValueError('tensor path')
    return row
