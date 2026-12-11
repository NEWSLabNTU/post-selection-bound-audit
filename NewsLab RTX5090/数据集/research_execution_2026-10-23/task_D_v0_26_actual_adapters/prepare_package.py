"""Copy only current code and tiny registered metadata; never copies old results."""
import argparse,csv,gzip,hashlib,json,shutil,tarfile
from pathlib import Path

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
    p=argparse.ArgumentParser();p.add_argument('--official',type=Path,required=True);p.add_argument('--workspace',type=Path,required=True);p.add_argument('--package-name',default='package');a=p.parse_args()
    here=Path(__file__).resolve().parent;dest=here/a.package_name;dest.mkdir()
    def copy(src,rel):
        out=dest/rel;out.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,out);return out
    for src in (here/'code').glob('*.py'):copy(src,Path('D')/src.name)
    copy(here/'server_run.py','server_run.py')
    for src in (a.official/'task_C_v1_8/code').glob('*.py'):copy(src,Path('C')/src.name)
    eroot=a.official/'task_E/v0_12_tiny_artifact_binding'
    for src in (eroot/'code').glob('*.py'):copy(src,Path('E/code')/src.name)
    for src in (eroot/'config').rglob('*'):
        if src.is_file():copy(src,Path('E/config')/src.relative_to(eroot/'config'))
    ap=copy(a.official/'task_A/outputs/full_v1_0_2_final/train_anchors_stride_02s_cap500.csv.gz','inputs/A.csv.gz')
    assert sha(ap)=='355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3'
    tiny=json.loads((dest/'E/config/tiny_test_batches.json').read_text(encoding='utf-8'))
    with gzip.open(ap,'rt',encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
    keyed={(r['recording_id'],int(r['actual_anchor_timestamp_us'])):r for r in rows};selected=[]
    for batch in tiny:
        bid=batch['test_batch_id'];copy(a.workspace/'task_D_v0_6_batch_plan_and_tiny_tests/server_results/attempt3/lists'/(bid+'.cbound.json'),Path('inputs')/(bid+'.cbound.json'))
        for row in batch['anchors']:
            r=dict(keyed[(row['recording_id'],int(row['actual_anchor_timestamp_us']))]);r['batch_id']=bid;selected.append(r)
    with gzip.open(dest/'inputs/dispatch.csv.gz','wt',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(selected[0]));w.writeheader();w.writerows(selected)
    files={p.relative_to(dest).as_posix():sha(p) for p in dest.rglob('*') if p.is_file()}
    (dest/'FILES.json').write_text(json.dumps(files,sort_keys=True,indent=2)+'\n',encoding='utf-8')
    archive=here/(a.package_name+'.tar.gz')
    with tarfile.open(archive,'x:gz') as tar:
        for src in sorted(dest.rglob('*')):
            if src.is_file():tar.add(src,arcname=src.relative_to(dest).as_posix())
    print(json.dumps({'files':len(files),'archive_sha256':sha(archive),'bytes':archive.stat().st_size}))
if __name__=='__main__':main()
