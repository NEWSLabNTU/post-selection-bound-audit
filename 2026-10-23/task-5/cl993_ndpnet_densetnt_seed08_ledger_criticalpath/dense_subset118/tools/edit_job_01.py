"""subset_job.sh, before its first run: a shard process ended from outside (its own alarm, 142; memory, 137) counts as a failed forward, 100, and is tried once more, as in the N2 job."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'code/subset_job.sh'; t = p.read_text(encoding='utf-8'); a = '''"$J/specs/$tag.json" > "$J/runs/$tag.log" 2>&1
  rc=$?; log "SHARD_RC $tag rc=$rc $(tail -1 "$J/runs/$tag.log" | cut -c1-300)"; return "$rc"
'''
assert t.count(a) == 1; p.write_bytes(t.replace(a, a.replace('; return "$rc"', '; [ "$rc" -gt 128 ] && rc=100; return "$rc"')).encode()); print('ok')
