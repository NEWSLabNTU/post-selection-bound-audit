set -eu
r=/home/thsxw/cl812_s06_rehearsal_01
find "$r" -name INDEX.json -print
sha256sum "$r/ledgers/formal/INDEX.json" "$r/candidate_01/scoring_entries.py" /home/thsxw/cl812_s06_production_01/groups.json
df -B1 "$r"
