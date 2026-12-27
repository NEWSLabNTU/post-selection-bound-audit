# Read-only precheck for the pooled candidate-range bands (research 11, 2026-12-23).  Writes nothing.  Prints SHA-256
# of the registered code files each band program will import (AutoBot deploy dev35; DenseTNT T1 code copy), the modes
# and owners of the folders above the stored files, the sizes of the files each program will read, the interpreter
# digest and free memory.  Opens no stored output file.
echo "HOST $(hostname) UID $(id -u)"
echo "PY $(sha256sum /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python | cut -c1-64)"
AD=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35
DD=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/code/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35
for f in womdr/__init__.py womdr/common.py womdr/draws.py womdr/items18.py frozen/statistics_core.py frozen/cl155_posthoc.py frozen/cl172_analysis.py frozen/cl172_sampler.py cl131/__init__.py cl131/cache_build.py cl131/ledger.py cl131/scoring.py cl131/semantics.py cl131/common.py cl131/model_adapter.py cl131/native_rows.py; do
  echo "ABCODE $f $(sha256sum "$AD/$f" 2>&1 | cut -c1-64)"
  echo "DTCODE $f $(sha256sum "$DD/$f" 2>&1 | cut -c1-64)"
done
stat -c 'MODE %a %U %n' "$AD" "$AD/womdr" "$AD/frozen" "$AD/cl131" 2>&1
AB=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root
stat -c 'MODE %a %U %n' "$AB" "$AB/seed" "$AB/shared" "$AB/seed/20261006" "$AB/seed/20261007" "$AB/seed/20261008" 2>&1
stat -c 'FILE %a %U %h %s %n' "$AB/shared/INDEX_RECEIPT.json" 2>&1
for s in 20261006 20261007 20261008; do
  stat -c 'FILE %a %U %h %s %n' "$AB/seed/$s/SEED_AGGREGATES.json" "$AB/seed/$s/INPUT_STATUS.json" "$AB/seed/$s/store_$s.npz" "$AB/seed/$s/window_quantities.csv" 2>&1
done
WF=/home/thsxw/WF-MAIN-CL1313-a01
stat -c 'MODE %a %U %n' "$WF" 2>&1
for s in 06 07 08; do
  stat -c 'MODE %a %U %n' "$WF/WF-MAIN-CL1313-$s-a01" "$WF/WF-MAIN-CL1313-$s-a01/private" 2>&1
  stat -c 'FILE %a %U %h %s %n' "$WF/WF-MAIN-CL1313-$s-a01/private/REDUCED.bin" 2>&1
done
DT=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1
stat -c 'MODE %a %U %n' "$DT" "$DT/restricted" "$DT/restricted/20261006" "$DT/restricted/20261007" "$DT/restricted/20261008" "$DT/code" 2>&1
ls -d /home/thsxw/womd_recv_v1/*band* /home/thsxw/*band* 2>/dev/null || echo "BAND_NONE"
free -g | sed -n 2p
uptime
date '+DATE %F %T %z'
