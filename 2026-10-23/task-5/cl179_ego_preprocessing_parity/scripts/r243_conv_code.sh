# CL179 read-only: SHA of deployed scene-conversion code copies under the code/ tree only (no data, no runtime, no outputs).
set -u
P=/mnt/disk1/thsxw/unitraj_av2_v1/code
echo "== host $(hostname) $(date -Is)"
for d in "$P"/*/ "$P"/*/C/ "$P"/*/code/ "$P"/*/package/C/; do
  [ -f "$d/anchor_81_adapter.py" ] || continue
  for f in production_entry.py anchor_81_adapter.py anchor_backward_velocity_adapter.py recording_worker.py; do
    [ -f "$d/$f" ] && nice -n 19 ionice -c2 -n7 sha256sum "$d/$f"
  done
done
echo "== end $(date -Is)"
