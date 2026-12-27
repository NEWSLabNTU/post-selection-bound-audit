# Read-only inventory for the pooled candidate-range bands (DISPATCH_POOLED_BANDS_WOMD_20261223.md aed372f9..., section 2
# item 1; research 11, 2026-12-23).  Writes nothing.  Opens no private or result file: names, modes, owners and sizes
# only for stored outputs; SHA-256 only for code files.  Names-only listing inside the three models' own run folders.
echo "HOST $(hostname) UID $(id -u)"
# DenseTNT T1 (restricted account): the three private rows and seed records, sizes only
DT=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1
for s in 20261006 20261007 20261008; do
  for f in seed.json actions.jsonl components.npz; do stat -c 'DT %a %U %h %s %n' "$DT/restricted/$s/$f" 2>&1; done
done
stat -c 'DT %a %U %h %s %n' "$DT/restricted/joint.json" 2>&1
DD=$DT/code/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35
for f in womdr/__init__.py womdr/common.py womdr/draws.py womdr/items18.py frozen/statistics_core.py frozen/cl155_posthoc.py frozen/cl172_analysis.py frozen/cl172_sampler.py; do
  echo "DTCODE $f $(sha256sum "$DD/$f" 2>&1 | cut -c1-64)"
done
# AutoBot formal read (CL436): seed folders, names and sizes
AB=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
stat -c 'ABDIR %a %U %n' "$AB" "$AB/run-root" 2>&1
for s in 20261006 20261007 20261008; do
  find "$AB/run-root/seed/$s" -maxdepth 2 -printf 'AB %m %u %n %s %P\n' 2>&1 | sed "s|^AB |AB $s |"
done
find "$AB/run-root" -maxdepth 1 -printf 'ABTOP %m %u %s %P\n' 2>&1
find "$AB/run-root/shared" -maxdepth 1 -printf 'ABSHARED %m %u %s %P\n' 2>&1
AD=$AB/deploy/dev35
for f in womdr/__init__.py womdr/common.py womdr/draws.py womdr/items18.py womdr/seed_main.py womdr/scoring.py frozen/statistics_core.py frozen/cl155_posthoc.py frozen/cl172_analysis.py frozen/cl172_sampler.py; do
  echo "ABCODE $f $(sha256sum "$AD/$f" 2>&1 | cut -c1-64)"
done
# Wayformer WOMD first read (CL1313/CL1328): where the per-seed private records and the reader code are, names only
for R in /home/thsxw/WF-MAIN-CL1313-a01 /home/thsxw/WF-MAIN-CL1313-a01.server23 /home/thsxw/WF_CPU_CL1328; do
  stat -c 'WFDIR %a %U %n' "$R" 2>&1
  find "$R" -maxdepth 7 \( -name REDUCED.bin -o -name NATIVE_PRIVATE.json -o -name ADMIN_PRIVATE.json -o -name reduced.py -o -name items18_k31.py -o -name statistics_core.py -o -name cl155_posthoc.py -o -name cl172_analysis.py -o -name native.py -o -name 'exit.json' \) -printf 'WF %m %u %n %s %p\n' 2>&1 | head -60
done
free -g | sed -n 2p
uptime
date '+DATE %F %T %z'
