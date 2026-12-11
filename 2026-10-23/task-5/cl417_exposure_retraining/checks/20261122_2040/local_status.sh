# CL417 local check. Read-only: newer dispatches naming CL417, the discipline's scope, delivered manifests against current bytes.
export LC_ALL=C
T=/d/Codex/2026-10-23/task-5
C=$T/cl417_exposure_retraining
echo "=== time"
date -Iseconds
echo "=== md files newer than the last CL417 status that name CL417"
find "$T" -maxdepth 3 -type f -name '*.md' -newer "$C/STATUS_CL417_2026-11-21_2216_restart_on_evo.md" \
  -not -path '*/cl141_*' -not -path '*/cl186_*' -not -path '*/cl190_*' -print0 | xargs -0 -r grep -liE 'cl ?417' --
echo "=== lines naming CL417 in those files"
find "$T" -maxdepth 3 -type f -name '*.md' -newer "$C/STATUS_CL417_2026-11-21_2216_restart_on_evo.md" \
  -not -path '*/cl141_*' -not -path '*/cl186_*' -not -path '*/cl190_*' -print0 | xargs -0 -r grep -niHE 'cl ?417' -- | cut -c1-520
echo "=== check discipline v2"
D=$T/cl494_executor_violations/DISPATCH_CHECK_DISCIPLINE_v2.md
sha256sum "$D"
cat "$D"
cd "$C" || exit 3
for m in SHA256SUMS_CL417_STAGE_A.txt SHA256SUMS_CL417_LAUNCH.txt; do
  echo "=== manifest $m"
  sha256sum "$m"
  echo "entries=$(wc -l < "$m")"
  sha256sum -c --quiet "$m" 2>/dev/null
done
echo "=== end"
