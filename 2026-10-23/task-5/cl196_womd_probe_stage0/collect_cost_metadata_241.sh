nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES=''
nice -n 19 python3 -B - <<'PY'
import json,pathlib
root=pathlib.Path('/mnt/evo/thsxw/womd_probe')
rows=[]
track_total=0
for p in sorted((root/'converted').glob('*/conversion_stats.json')):
    stat=json.loads(p.read_text())
    stat['directory_bytes_after_stats']=sum(f.stat().st_size for f in p.parent.iterdir() if f.is_file())
    rows.append(stat)
    for line in (p.parent/'raw_identity.jsonl').read_text().splitlines():
        track_total+=len(json.loads(line)['track_ids'])
candidates=json.loads((root/'stage0/candidate_summary.json').read_text())
candidate_total=sum(int(n)*count for n,count in candidates['candidate_N_distribution'].items())
value=dict(shards=rows,raw_track_occurrences=track_total,context_candidate_occurrences=candidate_total,
           history_all_invalid_track_occurrences=track_total-candidate_total-candidates['valid_windows'],
           training_v1_1_shard_count=None,training_v1_1_mean_shard_bytes=None,
           training_extrapolation='unknown: no bound v1.1 training count/average size; no training login or listing performed')
print('RESULT_JSON '+json.dumps(dict(name='cost_and_exclusion_metadata.json',value=value)))
PY
df -B1 /mnt/evo
