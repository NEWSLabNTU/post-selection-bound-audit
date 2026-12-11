# CL548: the items the cross-check left uncertain, settled by reading 142 (note 02 A.1).  Read-only: prints only, no signal, nothing started
# that stays; named paths of this task only.  No content of a data file is printed.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "NOW $(date -Iseconds)"
W=/home/thsxw/wf_train
T=/tmp3/thsxw_wf
MK=$T/repack/markers
XM=$T/xfer/markers
L=$T/repack/lzf
for f in $MK/*.ok; do
  p=${f##*/}; p=${p%.ok}
  a=no; grep -qE '^VERIFY .*"differences": 0[,}]' "$f" && a=yes
  b=no; grep -qE '^VERIFY .*"groups_compared": [0-9]+[,}]' "$f" && b=yes
  c=no; grep -qF "\"dst\": \"$L/$p/0.h5\"" "$f" && c=yes
  v=$(cat "$XM/$p.verified"); d=no; [[ $v =~ ^[0-9a-f]{64}$ ]] && d=yes
  e=no; cmp -s "$T/data/$p/file_list.pkl" "$L/$p/file_list.pkl" && e=yes
  echo "BATCH $p differences_line=$a compared_line=$b dst_line=$c receipt=$d file_list_copy=$e h5_bytes=$(stat -c %s "$L/$p/0.h5")"
done
P=$T/pilot2
for p in 2562641 2562650; do
  echo "PILOT pid=$p cwd=$(readlink /proc/$p/cwd) fd1=$(readlink /proc/$p/fd/1) ppid=$(awk '{print $4}' /proc/$p/stat)"
done
echo "PILOT_SHA $(sha256sum < $P/code/run_dual.sh | cut -c1-64)"
echo "PILOT_ENDS $(grep -c '^=== D[12]_.* end rc=0 ' $P/run_dual.log)"
echo "REPACK_FD1 $(readlink /proc/978136/fd/1)"
E=$T/ddptest/ddpt_ddp3_s20261006/runs/be0e1184b3664e22b231a7d71302e821/run_events_rank1.jsonl
echo "MIG_EVENT $(grep -F '"gpu_bus_checked"' $E | head -n 1)"
echo "MIG_DEVICE $(grep -F '"kind":"device"' $E | head -n 1)"
echo "ROOT avail=$(df -B1 --output=avail / | tail -n 1 | tr -d ' ') iavail=$(df --output=iavail / | tail -n 1 | tr -d ' ')"
/usr/bin/python3 -I -S -B - <<'BOUND'
import hashlib
import json
import os

f = {k: v['value'] for k, v in json.load(open('/home/thsxw/wf_train/configs/gate2b_s1_pin.json'))['fields'].items()}
want = {os.path.join(f['site_pth_bindings']['purelib'], k): v for k, v in f['site_pth_bindings']['files'].items()}
want.update({os.path.join(f['site_pth_bindings']['purelib'], k): v for k, v in f['bound_import_sha256'].items()})
want.update({os.path.join(f['unitraj_root'], k): v for k, v in f['bound_source_sha256'].items()})
for k in ('upstream_config_yaml', 'method_yaml'):
    want[f[k]['path']] = f[k]['sha256']
differ = []
for path, sha in sorted(want.items()):
    try:
        with open(path, 'rb') as h:
            got = hashlib.sha256(h.read()).hexdigest()
    except OSError as exc:
        got = repr(exc)
    if got != sha:
        differ.append(path)
print('BOUND files=%d differ=%d %s' % (len(want), len(differ), differ))
BOUND
echo END_UNCERTAIN
