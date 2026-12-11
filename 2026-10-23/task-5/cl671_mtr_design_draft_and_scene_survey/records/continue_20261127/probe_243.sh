nvidia-smi
set -eu
date -Iseconds
python3 -I -B - train-s02-batch-0001 /mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/train-s02-batch-0001 <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0002 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0003 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0004 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0005 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0006 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0007 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0008 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0009 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0010 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0011 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0012 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0013 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0014 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0015 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0016 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0017 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0018 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0019 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - train-s02-batch-0020 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/scenes/index <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
python3 -I -B - dev /mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1 <<'PY'
import os, stat, sys
batch, path = sys.argv[1:]
try:
    mode = os.stat(path).st_mode
except FileNotFoundError:
    status = 'missing'
else:
    status = 'directory' if stat.S_ISDIR(mode) else 'other'
print('ROOT', batch, path, status, sep='\t')
PY
echo 'PART /mnt/disk1'
df -B1 --output=source,size,used,avail,pcent,target /mnt/disk1
echo SURVEY_END
