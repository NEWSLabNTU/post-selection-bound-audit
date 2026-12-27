# Read-only precheck for DenseTNT-CL1330-T1-a01-s6row-r1 (research 11, 2026-12-23).  Writes nothing.  Prints host,
# interpreter digest, the joinx-r2 folder's restricted files (mode, owner, size, digest only; no content), the three
# registered core files and menu28.so of its code copy (digest), free space and the absence of any s6row folder.
S=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1_joinx_r2
D=$S/code/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35
echo "HOST $(hostname) UID $(id -u)"
echo "PY $(sha256sum /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python | cut -c1-64)"
stat -c 'DIR %a %U %n' "$S" "$S/restricted"
for f in RECORD.json joint_projection_supp.json; do
  stat -c 'FILE %a %U %h %s %n' "$S/restricted/$f"
  echo "SHA $f $(sha256sum "$S/restricted/$f" | cut -c1-64)"
done
echo "RESTRICTED_NAMES $(ls -A "$S/restricted" | tr '\n' ' ')"
for f in frozen/cl485_core.py frozen/cl474_core.py cl298/cl240_core.py cl298/menu28.so; do
  echo "CORE $f $(sha256sum "$D/$f" | cut -c1-64)"
done
echo "FREE_KIB $(df -k --output=avail /home | tail -1)"
ls -d /home/thsxw/womd_recv_v1/*s6row* 2>/dev/null || echo "S6ROW_NONE"
date '+DATE %F %T %z'
