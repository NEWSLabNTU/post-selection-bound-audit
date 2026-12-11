N=/home/thsxw/cl131/cl449_blindfit; R=$N/rehearsal___VER__
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cat $R/queue.log; cat $R/queue.done 2>/dev/null
env -i PATH=/usr/bin:/bin $PY -I -B - "$R" <<'EOF'
import hashlib, json, os, sys
R = sys.argv[1]
STABLE_SEAL = ('schema', 'handoff_sha256', 'entry_version', 'system')
out, ok_all = {}, True
for s in (20261006, 20261007, 20261008):
    rec, seal, data = {}, {}, {}
    for k in (1, 2):
        lid = 'R%d-s%d' % (k, s)
        p = os.path.join(R, 'run_s%d_R%d' % (s, k), 'public', lid, 'RECEIPT.json')
        rec[k] = json.loads(open(p, 'rb').read()) if os.path.exists(p) else None
        sd = os.path.join(R, 'run_s%d_R%d' % (s, k), 'sealed', 's%d' % s)
        if os.path.lexists(sd):
            os.chmod(sd, 0o500)
            for f in ('HANDOFF.bin', 'SEAL.json'):
                os.chmod(os.path.join(sd, f), 0o400)
            data[k] = open(os.path.join(sd, 'HANDOFF.bin'), 'rb').read()
            seal[k] = json.loads(open(os.path.join(sd, 'SEAL.json'), 'rb').read())
            for f in ('HANDOFF.bin', 'SEAL.json'):
                os.chmod(os.path.join(sd, f), 0)
            os.chmod(sd, 0)
    v = {}
    v['both_receipts'] = rec[1] is not None and rec[2] is not None
    v['both_success'] = v['both_receipts'] and rec[1]['status'] == rec[2]['status'] == 'SUCCESS'
    v['same_key_sets'] = v['both_receipts'] and list(rec[1]) == list(rec[2])
    diff = sorted(set(k for k in set(rec[1] or {}) | set(rec[2] or {}) if (rec[1] or {}).get(k) != (rec[2] or {}).get(k)))
    v['only_launch_id_and_utc_differ'] = diff == ['launch_id', 'receipt_utc']
    v['launch_ids_as_expected'] = v['both_receipts'] and rec[1]['launch_id'] == 'R1-s%d' % s and rec[2]['launch_id'] == 'R2-s%d' % s
    v['both_seals'] = 1 in data and 2 in data
    v['handoff_bytes_identical'] = v['both_seals'] and data[1] == data[2]
    v['receipt_digest_is_file_digest'] = v['both_seals'] and all(
        hashlib.sha256(data[k]).hexdigest() == rec[k]['handoff_sha256'] for k in (1, 2))
    v['seal_stable_fields_equal'] = v['both_seals'] and all(seal[1][f] == seal[2][f] for f in STABLE_SEAL)
    v['seal_records_match_receipts'] = v['both_seals'] and all(
        seal[k]['handoff_sha256'] == rec[k]['handoff_sha256'] and seal[k]['launch_id'] == rec[k]['launch_id']
        and seal[k]['sealed_utc'] == rec[k]['receipt_utc'] and seal[k]['system'] == s for k in (1, 2))
    v['dates_distinct'] = v['both_receipts'] and rec[1]['receipt_utc'] != rec[2]['receipt_utc']
    v['all'] = all(v.values())
    ok_all &= v['all']
    out[str(s)] = {'verdict': v, 'R1': rec[1], 'R2': rec[2], 'seal': seal, 'differing_receipt_fields': diff,
              'handoff_sha256': hashlib.sha256(data[1]).hexdigest() if 1 in data else None,
              'handoff_len': len(data[1]) if 1 in data else None}
    print(s, 'ALL' if v['all'] else 'FAIL', [k for k, x in v.items() if not x], out[str(s)]['handoff_sha256'], out[str(s)]['handoff_len'])
out['all_pass'] = ok_all
json.dump(out, open(os.path.join(R, 'REHEARSAL_COMPARE.json'), 'w'), indent=1, sort_keys=True)
sys.exit(0 if ok_all else 1)
EOF
echo compare_rc=$?
