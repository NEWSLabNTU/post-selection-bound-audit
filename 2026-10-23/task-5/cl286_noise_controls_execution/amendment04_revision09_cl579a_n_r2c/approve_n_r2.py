"""Future launch only. Delivered but NOT executed under CL568."""
from pathlib import Path
import argparse,datetime,hashlib,json,re,sys
C=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def check(name,observed,expected):
    print(json.dumps(dict(name=name,observed=observed,expected=expected)),flush=True)
    if observed!=expected:raise ValueError(name)
def main():
    p=argparse.ArgumentParser();p.add_argument('--ruling',type=Path,required=True);p.add_argument('--ruling-sha',required=True);p.add_argument('--hours',type=float,required=True);p.add_argument('--cl308-window-released',action='store_true');p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    if not a.ruling.is_absolute() or not re.fullmatch('[0-9a-f]{64}',a.ruling_sha) or not 0<a.hours<1000:raise ValueError('invalid ruling path/digest/time window')
    check('launch ruling',sha(a.ruling),a.ruling_sha)
    review=json.loads((C/'REVIEW_IDENTITIES.json').read_bytes())
    for name,value in review.items():check(name,sha(C/name),value)
    plan=json.loads((C/'n_payload/PLAN.json').read_bytes());cfg=json.loads((C/'n_payload/production_config.json').read_bytes());formal=Path(plan['formal_log'])
    check('formal journal SHA',sha(formal),'017709bb8eeb824d884bfc4244caca73f90ea9ab0dc7316155e5c5e18eeca416')
    sys.path.insert(0,str(C/'n_payload/candidate'));from cl286_controller import last_number
    check('formal last number',last_number(formal.read_bytes()),46)
    now=datetime.datetime.now(datetime.timezone.utc)
    value=dict(approved=True,launch_ruling_path=str(a.ruling),launch_ruling_sha256=a.ruling_sha,cl308_window_released=a.cl308_window_released,not_before_utc=now.isoformat(),expires_at_utc=(now+datetime.timedelta(hours=a.hours)).isoformat(),training_watch=cfg['training_watch'],formal_log_sha256=sha(formal),formal_last_number=46,payload_manifest_sha256=sha(C/'n_payload/PAYLOAD_MANIFEST.json'),uploader_sha256=sha(C/'p14_upload_n.py'),driver_sha256=sha(C/'p14_native_driver.py'),lock_holder_sha256=sha(C/'p14_lock_holder.py'),local_helpers_manifest_sha256=sha(C/'LOCAL_HELPERS.json'),local_helpers=json.loads((C/'LOCAL_HELPERS.json').read_bytes()))
    with a.output.open('x',encoding='utf-8') as f:json.dump(value,f,indent=2);f.write('\n')
    print(json.dumps(dict(output=str(a.output),sha256=sha(a.output),approval=value)),flush=True)
if __name__=='__main__':main()
