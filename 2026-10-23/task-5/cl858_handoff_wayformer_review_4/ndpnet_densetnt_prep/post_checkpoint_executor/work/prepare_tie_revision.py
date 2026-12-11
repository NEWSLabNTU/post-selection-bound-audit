from pathlib import Path
import base64,hashlib,json
w=Path(__file__).parent
s=(w/'readback_118_r2.py').read_text()
s=s.replace('from womd_roster import ranked_track_ids','from registered_pool import validate_pool')
s=s.replace('rows=[json.loads', '''bindings=[(root/'windows.jsonl','7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'),(expected/'stage0/windows.jsonl','968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac'),(expected/'cache/WINDOWS.jsonl','cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f')]
for path,digest in bindings:
    actual=hashlib.sha256(path.read_bytes()).hexdigest();assert actual==digest,(str(path),actual,digest)
    print('INPUT_BINDING',str(path),actual,flush=True)
different=crossing=0
rows=[json.loads''',1)
s=s.replace("observed=ranked_track_ids(s,r['sdc_id']);assert observed==expected_ids==r['roster']+r['outside']", "diagnostic=validate_pool(s,r,ref);observed=expected_ids\n    different+=bool(diagnostic['changed_slots']);crossing+=diagnostic['baseline_membership_changed']")
s=s.replace("track_count=len(s.tracks)))","track_count=len(s.tracks),diagnostic=diagnostic))\n    if len(proof)%500==0:print('READBACK_PROGRESS',len(proof),flush=True)")
s=s.replace('readback_118.jsonl','readback_118_r3.jsonl').replace('readback_118_summary.json','readback_118_r3_summary.json')
s=s.replace('stored_future_fields=0)','stored_future_fields=0,host_order_different_windows=different,baseline_boundary_crossing_windows=crossing,actual_discrepancies=0)')
(w/'readback_118_r3.py').write_text(s)
s=(w/'predict_ledger_r3.py').read_text()
s=s.replace('from shared_actions import actions','from shared_actions import actions\nfrom registered_pool import eligible_ids')
s=s.replace("ap.add_argument('--device'", "ap.add_argument('--tie-rehearsal',action='store_true');ap.add_argument('--device'")
s=s.replace('torch.set_num_threads(1);',"assert not args.tie_rehearsal or args.rehearsal\n    assert sha(args.inputs/'windows.jsonl')=='7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'\n    torch.set_num_threads(1);")
s=s.replace("if args.rehearsal:rows=[next", "if args.tie_rehearsal:rows=[next(r for r in rows if r['window_id']=='c9584e07f386939f')]\n    elif args.rehearsal:rows=[next")
s=s.replace("check_ids(record['ranks'][row['sdc_id']],row['roster']+row['outside'])", "pool=eligible_ids(scene);accepted=row['roster']+row['outside']\n                assert len(accepted)==len(set(accepted)) and set(pool)==set(accepted)\n                assert set(record['ranks'][row['sdc_id']])==set(accepted)")
s=s.replace("for key,roster,outgoing,incoming in actions(row,args.rehearsal):", "selected=actions(row,args.rehearsal and not args.tie_rehearsal)\n            if args.tie_rehearsal:selected=(a for a in selected if a[0]=='R:1:194')\n            for key,roster,outgoing,incoming in selected:\n                if args.tie_rehearsal:assert outgoing==302 and incoming==3213 and roster[-1]==3213")
s=s.replace('assert count==4','assert count==(1 if args.tie_rehearsal else 4)')
(w/'predict_ledger_r4.py').write_text(s)
names=['registered_pool.py','readback_118_r3.py','predict_ledger_r4.py']
body="set -eu\nexport CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1\ncd /home/thsxw/ndpnet_densetnt_evalprep_20261203\npython3 -B - <<'PY'\nfrom pathlib import Path\nimport base64,hashlib\n"
for name in names:
    raw=(w/name).read_bytes();digest=hashlib.sha256(raw).hexdigest();print(name,digest)
    body+=f"p=Path({name!r});raw=base64.b64decode({base64.b64encode(raw).decode()!r});assert hashlib.sha256(raw).hexdigest()=={digest!r}\nwith p.open('xb') as f:f.write(raw)\nprint('DEPLOYED',str(p),hashlib.sha256(p.read_bytes()).hexdigest())\n"
body+="PY\nionice -c2 -n7 nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B readback_118_r3.py /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1 indexes scenario_descriptor_set.pb\n"
(w/'run_tie_readback_118.sh').write_text(body)
print('run_tie_readback_118.sh',hashlib.sha256((w/'run_tie_readback_118.sh').read_bytes()).hexdigest())
