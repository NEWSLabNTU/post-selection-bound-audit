"""Build a 243-side check script for one seed from its RUN_LINEAGE.jsonl: 100 checkpoint_sha256 + logical_bytes vs checkpoints_all/."""
import json, sys, pathlib
seed = sys.argv[1]
rows = [json.loads(l) for l in open(f'staging/s{seed}/RUN_LINEAGE.jsonl', encoding='utf-8')]
ck = [r for r in rows if r.get('kind') == 'checkpoint_complete']
assert len(ck) == 100 and [r['epoch'] for r in ck] == list(range(1, 101)), 'lineage shape'
D = f'/mnt/disk1/thsxw/unitraj_av2_v1/backup/nuplan_formal_ckpt_2026-11-17/s{seed}/checkpoints_all'
sums = ''.join('%s  %s\n' % (r['checkpoint_sha256'], pathlib.PurePosixPath(r['checkpoint_path']).name) for r in ck)
sizes = ''.join('%d %s\n' % (r['publication']['logical_bytes'], pathlib.PurePosixPath(r['checkpoint_path']).name) for r in ck)
open(f'scripts/s3v_{seed}.sh', 'w', newline='\n').write(f'''nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader
cd {D} || exit 4
echo "nfiles=$(ls | wc -l)"
sha256sum -c - <<'SUMS' | tee /dev/stderr | grep -c ': OK$'
{sums}SUMS
echo "sha_check_rc=${{PIPESTATUS[0]}}"
diff <(stat -c '%s %n' * | sort -k2) <(sort -k2 <<'SIZES'
{sizes}SIZES
) && echo SIZES_OK
''')
print(seed, 'ok', ck[-1]['checkpoint_sha256'][:8])
