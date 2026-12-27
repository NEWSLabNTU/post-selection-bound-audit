nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader
set -eu
nice -n 19 date -Is
echo 'Expected: live NAS mount and readable directory on authorized relay path; relay itself may be absent'
nice -n 19 findmnt -rn -M /home/thsxw/labdrive_home -o SOURCE,TARGET,FSTYPE
nice -n 19 python3 -I -B - <<'PY'
import os
base='/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203'
for p in [base,base+'/cl1169_recv_relay']:
 try:
  fd=os.open(p,os.O_DIRECTORY|os.O_RDONLY)
 except FileNotFoundError:
  if p==base: raise
  print('RELAY_NOT_CREATED',p)
  continue
 try:
  print('OPEN_DIRECTORY_READ_ONLY',p,'read+traverse',os.access(p,os.R_OK|os.X_OK),'nice',os.nice(0))
  assert os.access(p,os.R_OK|os.X_OK)
 finally:os.close(fd)
print('MOUNT_READABLE')
PY
nice -n 19 date -Is
