nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
date -Iseconds; hostname
B=/mnt/disk1/thsxw/cl417_exposure
for p in /mnt /mnt/disk1 /mnt/disk1/thsxw; do [ -L "$p" ] && { echo "STOP: $p is a symlink"; exit 3; }; done
if [ -e "$B" ] || [ -L "$B" ]; then echo "STOP: $B already exists"; ls -ld "$B"; exit 3; fi
mkdir -m 0755 "$B" || { echo "STOP: mkdir base failed"; exit 3; }
for r in mx my p1 smoke; do mkdir -m 0755 "$B/$r" || { echo "STOP: mkdir $r failed (exists or race)"; exit 3; }; done
python3 - "$B" <<'PYR'
import json, os, sys, socket, time, uuid
B = sys.argv[1]
FORMAL = ['/mnt/disk1/thsxw/unitraj_av2_v1', '/mnt/disk1/thsxw/unitraj_av2_v1/backup/nuplan_formal_ckpt_2026-11-17',
          '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3', '/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3',
          '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder', '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5']
ok = True
for r in ['', 'mx', 'my', 'p1', 'smoke']:
    p = os.path.join(B, r) if r else B
    real = os.path.realpath(p)
    inside = [f for f in FORMAL if real == f or real.startswith(f + '/')]
    st = os.lstat(p)
    entries = os.listdir(p)
    row = {'path': p, 'realpath': real, 'realpath_equal': real == p.rstrip('/'), 'inside_formal_tree': inside, 'is_symlink': os.path.islink(p),
           'uid': st.st_uid, 'mode': oct(st.st_mode & 0o7777), 'entries': entries}
    ok &= row['realpath_equal'] and not inside and not row['is_symlink'] and (entries == [] or r == '')
    print(json.dumps(row))
for r in ['mx', 'my', 'p1', 'smoke']:
    rec = {'schema': 'cl417-root-reservation-v1', 'root': os.path.join(B, r), 'task': 'CL417', 'host': socket.gethostname(),
           'created_unix': time.time(), 'nonce': uuid.uuid4().hex, 'purpose': {'mx': 'M_X run root', 'my': 'M_Y run root', 'p1': 'P1 provenance index and list building', 'smoke': 'disposable smoke roots'}[r]}
    path = os.path.join(B, r, 'RESERVATION.json')
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    os.write(fd, (json.dumps(rec, sort_keys=True) + '\n').encode()); os.close(fd)
    print('reserved', path, rec['nonce'])
print('RESERVATION_OK' if ok else 'RESERVATION_PROBLEM')
PYR
ls -la $B $B/*
df -B1 /mnt/disk1 | tail -1
