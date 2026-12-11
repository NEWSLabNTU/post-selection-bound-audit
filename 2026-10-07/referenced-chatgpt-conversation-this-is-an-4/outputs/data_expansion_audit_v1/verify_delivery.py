"""Verify the delivered evidence packet and fail-closed decision gate locally."""
import csv, hashlib, json, zipfile
from pathlib import Path
from provenance import assert_gate

ROOT = Path(__file__).resolve().parent
def digest(data): return hashlib.sha256(data).hexdigest()
def read(name): return json.loads((ROOT/name).read_text(encoding='utf-8-sig'))

def main():
    delivery=read('DELIVERY.json')
    packet=ROOT.parent/'data_expansion_audit_v1.zip'
    assert packet.stat().st_size==delivery['bytes']
    assert digest(packet.read_bytes())==delivery['sha256']
    with zipfile.ZipFile(packet) as z:
        assert z.testzip() is None
        manifest=json.loads(z.read('DELIVERY_MANIFEST.json'))
        assert len(z.namelist())==len(manifest)+1==delivery['members']
        assert not any(x.lower().endswith('.db') for x in z.namelist())
        for name,expected in manifest.items():
            assert digest(z.read(name))==expected, name
        for name in ['数据清单与扩量报告.md','100_recordings_historical_usage.csv','PROVENANCE_GATE.json','MODEL_PROVENANCE_AUDIT.json','FINAL_AUDIT.json']:
            assert digest((ROOT/name).read_bytes())==manifest[name]
    with (ROOT/'100_recordings_historical_usage.csv').open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==len({r['recording'] for r in rows})==len({r['vehicle_day'] for r in rows})==100
    assert sum(r['partition']=='ordinary_development' for r in rows)==80
    assert sum(r['partition']=='sealed_confirmation' for r in rows)==20
    assert all(r['complete_upstream_unseen_certified']=='False' for r in rows)
    assert all(r['gain_headroom_or_performance_evaluation_allowed']=='False' for r in rows)
    final=read('FINAL_AUDIT.json')
    assert final['data_integrity_passed'] and not final['scientific_provenance_gate_passed']
    assert final['raw_DB_SQL_queries']==0 and not final['future_GT_label_access']
    for operation in ['model_forward','feature_extraction','gain_generation','headroom_evaluation','selector_evaluation','risk_training','confirmation_label_access','unregistered_operation']:
        try: assert_gate(ROOT/'PROVENANCE_GATE.json',operation)
        except RuntimeError: pass
        else: raise AssertionError('Gate wrongly allows '+operation)
    assert_gate(ROOT/'PROVENANCE_GATE.json','byte_integrity')
    print('PASS: packet SHA, every member SHA, 100-recording table, 80/20 split, closed semantic-operation gate')

if __name__=='__main__': main()
