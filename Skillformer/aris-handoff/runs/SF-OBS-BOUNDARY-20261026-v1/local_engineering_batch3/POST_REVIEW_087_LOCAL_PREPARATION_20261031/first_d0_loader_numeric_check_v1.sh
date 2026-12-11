#!/bin/bash
# Command record only. Read-only engineering check; do not run without separate user approval.
set -eu

WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
PYTHON="$WORK/env/sf_server_cu128/bin/python"
TOOLS="$WORK/code/aris-handoff/tools"
LOADER="$TOOLS/formal_data_load_v6.py"
LOADER_SHA=fad526dd182859e6d8b64a95b4ff10d08fc3977329372cb929aa4da54893e5c2

read_pressure() {
  label=$1
  test -r /proc/loadavg
  test -r /proc/meminfo
  test -r /proc/pressure/io
  load1=$(awk 'NR==1 {print $1}' /proc/loadavg)
  mem_kib=$(awk '$1=="MemAvailable:" {print $2}' /proc/meminfo)
  io_some=$(awk '$1=="some" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
  io_full=$(awk '$1=="full" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
  test -n "$load1"
  test -n "$mem_kib"
  test -n "$io_some"
  test -n "$io_full"
  printf '%s load1=%s mem_available_kib=%s io_some_avg60=%s io_full_avg60=%s\n' \
    "$label" "$load1" "$mem_kib" "$io_some" "$io_full"
}

preflight=$(read_pressure PREFLIGHT)
printf '%s\n' "$preflight" >&2
load1=$(printf '%s\n' "$preflight" | sed -n 's/.*load1=\([^ ]*\).*/\1/p')
mem_kib=$(printf '%s\n' "$preflight" | sed -n 's/.*mem_available_kib=\([^ ]*\).*/\1/p')
io_some=$(printf '%s\n' "$preflight" | sed -n 's/.*io_some_avg60=\([^ ]*\).*/\1/p')
io_full=$(printf '%s\n' "$preflight" | sed -n 's/.*io_full_avg60=\([^ ]*\).*/\1/p')
test -n "$load1"
test -n "$mem_kib"
test -n "$io_some"
test -n "$io_full"
[[ "$load1" =~ ^[0-9]+(\.[0-9]+)?$ ]]
[[ "$mem_kib" =~ ^[0-9]+$ ]]
[[ "$io_some" =~ ^[0-9]+(\.[0-9]+)?$ ]]
[[ "$io_full" =~ ^[0-9]+(\.[0-9]+)?$ ]]
awk -v l="$load1" -v m="$mem_kib" -v s="$io_some" -v f="$io_full" \
  'BEGIN {exit !(l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0)}'

test -x "$PYTHON"
case "$(realpath "$PYTHON")" in
  "$WORK"/env/sf_server_cu128/*) ;;
  *) printf 'PYTHON_ESCAPES_DEPLOYED_ENV\n' >&2; exit 44 ;;
esac
test -f "$LOADER"
test ! -L "$LOADER"
test "$(stat -c %h "$LOADER")" -eq 1
test "$(stat -c %a "$LOADER")" = 400
test "$(sha256sum "$LOADER" | awk '{print $1}')" = "$LOADER_SHA"
for command_path in /usr/bin/nice /usr/bin/timeout /usr/bin/env /usr/bin/choom /usr/bin/prlimit; do
  test -x "$command_path"
done

/usr/bin/nice -n 19 \
/usr/bin/timeout -k 5 600 \
/usr/bin/env -i \
  PATH=/usr/bin:/bin \
  LANG=C.UTF-8 LC_ALL=C.UTF-8 \
  HOME="$WORK/tmp/home" \
  XDG_CACHE_HOME="$WORK/tmp/home/.cache" \
  XDG_CONFIG_HOME="$WORK/tmp/home/.config" \
  MPLCONFIGDIR="$WORK/tmp/mpl" \
  TMPDIR="$WORK/tmp/t" \
  PYTHONDONTWRITEBYTECODE=1 \
  CUDA_VISIBLE_DEVICES= \
  OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
/usr/bin/choom -n 1000 -- \
/usr/bin/prlimit --as=8589934592 -- \
"$PYTHON" -I -B - <<'PY'
import base64
import hashlib
import json
import os
import stat
import sys
from pathlib import Path

import numpy as np

WORK = Path("/mnt/disk1/thsxw/skillformer_obs_boundary_v1")
TOOLS = WORK / "code/aris-handoff/tools"
sys.path.insert(0, str(TOOLS))

import formal_data_load_v6 as loader
from formal_data_store_v5 import load_group

REQUEST_B64 = "ewogICJjb2RlX3NoYTI1NiI6IHsKICAgICJmb3JtYWxfZGF0YV9ib3VuZGFyeV92My5weSI6ICI0ZWZhY2U2MjVjZGJiM2M2MGM4ZjEzYjU0N2QyODRhOTQ5NDY2YjQ0Y2I3MjAzZDRkNTRhZjE0ZTI4NDlhNzliIiwKICAgICJmb3JtYWxfZGF0YV9ib3VuZGFyeV92NS5weSI6ICI4OWQyNWIzOTFjNGUwNjM0Yjc2MGRlNzA4MjMxMGJlNTRlMWQ5MjVjMGQ3ZDNlZjA5YWMyOTdiYzU5NDY0MWUwIiwKICAgICJmb3JtYWxfZGF0YV9leHRyYWN0X3YzLnB5IjogIjdhNDFhMWM0NDZmODE4MTI3YzdjMjBiOWE2ZmU4M2M2ZjQ5MDBjNzUzNDgyNTllYTJmODI2Y2E1NWRlZTkxNjEiLAogICAgImZvcm1hbF9kYXRhX2V4dHJhY3RfdjUucHkiOiAiMzI4OTVkZGZlZWQyNTNjYzljMDY4ZjAzZDcxNzE0OTY4ZTkwMzFmODMyYTk0ZjNiYmFiZWU1MDY2NjlhNGE0NCIsCiAgICAiZm9ybWFsX2RhdGFfbG9hZF92My5weSI6ICJhNjcwN2U0ZDBmNjUyM2IxOGI2MjEwOTNjODRjYmQ4ODI3MTUyNTIxOTA3YTAzZmFiNzc4NTg1MTA4ZDdjOWI2IiwKICAgICJmb3JtYWxfZGF0YV9sb2FkX3Y1LnB5IjogIjg3N2I0YzUyMmE4YmUyZDYzZGViZDM3MjY3OWQ5MzM1OTA4YjQ2MTg5ZmNiNzFkNWUyNjhmZTk4OGQ0ZjE4YWMiLAogICAgImZvcm1hbF9kYXRhX3N0b3JlX3Y1LnB5IjogImQ1ODQ5NjQwNDYwYTUzODY5MjQ3ZmMyZWQ3N2E2NTNiZTI0M2YzOGRhZDNmNzk4ZGVmZmMwYjQxZmExYTg4OGIiLAogICAgImZvcm1hbF9kYXRhX3N1cGVydmlzb3JfdjMucHkiOiAiZjk3MmQ2OWI0NzNjNjkxY2Y5ZTA3ZmNlMGQwMzMzZTNkMzc1MThlOGFlNjQ2YTRkMWVhMzM4OGU3NmNhZWYwMiIsCiAgICAiZm9ybWFsX251cGxhbl9wcm9jZXNzb3JfdjMucHkiOiAiNDVlMTMxM2I2MzNkZTk4ZWMwM2RkMTVjNzE3YTcyZGQyNTA5MmFhNWFkZTNlMzk1ZTZkMTVmZDNlY2U3YWU3YyIsCiAgICAiZm9ybWFsX251cGxhbl9zb3VyY2VfdjMucHkiOiAiODgxNjcwMzc4M2Y3MWIyNGEwMDkwZjJhZDg2YmVkYTJhMTQzYjkzNmM0OGE1Y2IzZDQ0NWMxZTU0NDY0MDYxYyIsCiAgICAiZm9ybWFsX251cGxhbl9zcWxfdjMucHkiOiAiYmIxMzc3OGFhYTlkYjhjZGZiZTEwNmU3YmJjYjdiNjUwMjNmYTU1Mzc4OTU2NTZjN2FiYjA4NGE3NDVhNGQwMyIsCiAgICAiZm9ybWFsX3RpbWVfZ3JpZF92My5weSI6ICI3OGRlMGU1MjY4YzNkNTZlZGFlZmFkZGJiMTYzNTMxZWYzNTAxMDRkNmMyMGZjODQ0MmIzYzc3YWZhZmEyNTM4IgogIH0sCiAgImNvbnRyYWN0X2lkIjogIlNGLU9CUy1CT1VOREFSWS0yMDI2MTAyNi12MSIsCiAgImRhdGFfYXJ0aWZhY3RzIjogewogICAgIkQwIjogewogICAgICAiaW5wdXRzIjogewogICAgICAgICJwYXJlbnRfbG9ncyI6IFsKICAgICAgICAgICIyMDIxLjA1LjE0LjAwLjAxLjE4X3ZlaC0zMCIKICAgICAgICBdLAogICAgICAgICJwYXRoIjogIi9tbnQvZGlzazEvdGhzeHcvc2tpbGxmb3JtZXJfb2JzX2JvdW5kYXJ5X3YxL3J1bnMvZmlyc3RfZDBfZXh0cmFjdF92MV8yMDI2MTAzMV9hdHRlbXB0MS9mb3JtYWxfb3V0cHV0L0QwL2lucHV0c19tYW5pZmVzdC5qc29uIiwKICAgICAgICAic2hhMjU2IjogIjIwZTBkMzVlMmFlMTM3OTkwOWUzNGVjNjM1YjM5MGZkNGRhMzc2OGMzOWJkN2FmY2U1YTM1ODI0M2VmOTE3YTciCiAgICAgIH0sCiAgICAgICJ0YXJnZXRzIjogewogICAgICAgICJwYXJlbnRfbG9ncyI6IFsKICAgICAgICAgICIyMDIxLjA1LjE0LjAwLjAxLjE4X3ZlaC0zMCIKICAgICAgICBdLAogICAgICAgICJwYXRoIjogIi9tbnQvZGlzazEvdGhzeHcvc2tpbGxmb3JtZXJfb2JzX2JvdW5kYXJ5X3YxL3J1bnMvZmlyc3RfZDBfZXh0cmFjdF92MV8yMDI2MTAzMV9hdHRlbXB0MS9mb3JtYWxfb3V0cHV0L0QwL3RhcmdldHNfbWFuaWZlc3QuanNvbiIsCiAgICAgICAgInNoYTI1NiI6ICJmNWIwN2FhZjhlMjM1OTQxNDFlY2I2YjhmMzEyNjQ1YjY2ZDZiMDVjYTM3MmY0YTQxNDk4ODAwNmQ2MGFkMDI3IgogICAgICB9CiAgICB9CiAgfSwKICAibm9fbW9kZWxfZXhlY3V0aW9uIjogdHJ1ZSwKICAibm9fc2NpZW50aWZpY19hbmFseXNpcyI6IHRydWUsCiAgInB1cnBvc2UiOiAiZmlyc3QgRDAgbG9hZGVyLXY2IGVuZ2luZWVyaW5nIHJvdW5kdHJpcCBhbmQgbnVtZXJpYyBpbnRlZ3JpdHkgY2hlY2siLAogICJyb2xlIjogIkQwIiwKICAic2NoZW1hIjogInNraWxsZm9ybWVyX2ZpcnN0X2QwX2xvYWRlcl9jaGVja19yZXF1ZXN0X3YxIgp9Cg=="
POLICY_B64 = "".join((
    "ewogICJjYW5kaWRhdGVfc3RhdHVzIjogIlBST1BPU0VEX0NPTlRST0xfT05MWV9OT1RfQ1VSUkVOVF9FWEVDVVRJT05fQVVUSE9SSVpBVElPTiIsCiAgImZv",
    "cm1hbF9kYXRhX2V4dHJhY3Rpb24iOiB7CiAgICAiYXV0aG9yaXplZCI6IHRydWUsCiAgICAiY29udHJvbF9zaGEyNTYiOiB7CiAgICAgICJjb250cmFjdCI6",
    "ICI3ODg5YmY5YWY4ZTg3NjAyNjZmOTkxNjU4Yzg0NzkyMjZhMTIyYzJlMzBlZjJmZWI3Y2M3YWQ2NmJmNjc0MzU0IiwKICAgICAgImZyZWV6ZSI6ICJlMzQ1",
    "MGEwY2ExYmE0OWQ3NGM4YmQxZWM1YzRiMzA3NTFkMjgwN2RlODlkMzgyNzBkN2UwN2NmZWU3OTQ0MzkyIiwKICAgICAgInBhcmVudHMiOiAiZmY1MjViNjk2",
    "YjJlMWNhZTU4NzZhMDU3NmJhNTYwZjhjNTc4NzEyZTQ3YjVmNDRhYzRiY2Y2N2IxNDI0YjRjYSIKICAgIH0sCiAgICAiZXhwaXJlc19hdCI6ICIyMDI2LTEx",
    "LTAzVDIzOjAwOjAwKzA4OjAwIiwKICAgICJsb2FkZXJfc2hhMjU2IjogImZhZDUyNmRkMTgyODU5ZTZkOGI2NGE5NWI0ZmYxMGQwOGZjMzk3NzMyOTM3MmNi",
    "OTI5YWE0ZGE1NDg5M2U1YzIiLAogICAgInJlcXVlc3Rfc2hhMjU2IjogImQxZWEwNjQ4N2UxZmU3MThkMmUwOGIxOTc2ZTJlMzI0NzQ1Zjg2NTNkZmU2MGMx",
    "MGRiYmFlYmZhZDI0NWY3ZWYiLAogICAgInJvbGVzIjogWwogICAgICAiRDAiCiAgICBdLAogICAgInNjb3BlIjogImZpcnN0IEQwIGVuZ2luZWVyaW5nIGxv",
    "YWRlciByb3VuZHRyaXAgb25seTsgaW5wdXRzIGFuZCB0YXJnZXRzOyBubyBtb2RlbCwgc2NvcmUsIGVycm9yIG9yIHNjaWVudGlmaWMgYW5hbHlzaXMiLAog",
    "ICAgInRvb2xfc2hhMjU2IjogewogICAgICAiZm9ybWFsX2RhdGFfYm91bmRhcnlfdjMucHkiOiAiNGVmYWNlNjI1Y2RiYjNjNjBjOGYxM2I1NDdkMjg0YTk0",
    "OTQ2NmI0NGNiNzIwM2Q0ZDU0YWYxNGUyODQ5YTc5YiIsCiAgICAgICJmb3JtYWxfZGF0YV9ib3VuZGFyeV92NS5weSI6ICI4OWQyNWIzOTFjNGUwNjM0Yjc2",
    "MGRlNzA4MjMxMGJlNTRlMWQ5MjVjMGQ3ZDNlZjA5YWMyOTdiYzU5NDY0MWUwIiwKICAgICAgImZvcm1hbF9kYXRhX2V4dHJhY3RfdjMucHkiOiAiN2E0MWEx",
    "YzQ0NmY4MTgxMjdjN2MyMGI5YTZmZTgzYzZmNDkwMGM3NTM0ODI1OWVhMmY4MjZjYTU1ZGVlOTE2MSIsCiAgICAgICJmb3JtYWxfZGF0YV9leHRyYWN0X3Y1",
    "LnB5IjogIjMyODk1ZGRmZWVkMjUzY2M5YzA2OGYwM2Q3MTcxNDk2OGU5MDMxZjgzMmE5NGYzYmJhYmVlNTA2NjY5YTRhNDQiLAogICAgICAiZm9ybWFsX2Rh",
    "dGFfbG9hZF92My5weSI6ICJhNjcwN2U0ZDBmNjUyM2IxOGI2MjEwOTNjODRjYmQ4ODI3MTUyNTIxOTA3YTAzZmFiNzc4NTg1MTA4ZDdjOWI2IiwKICAgICAg",
    "ImZvcm1hbF9kYXRhX2xvYWRfdjUucHkiOiAiODc3YjRjNTIyYThiZTJkNjNkZWJkMzcyNjc5ZDkzMzU5MDhiNDYxODlmY2I3MWQ1ZTI2OGZlOTg4ZDRmMThh",
    "YyIsCiAgICAgICJmb3JtYWxfZGF0YV9zdG9yZV92NS5weSI6ICJkNTg0OTY0MDQ2MGE1Mzg2OTI0N2ZjMmVkNzdhNjUzYmUyNDNmMzhkYWQzZjc5OGRlZmZj",
    "MGI0MWZhMWE4ODhiIiwKICAgICAgImZvcm1hbF9kYXRhX3N1cGVydmlzb3JfdjMucHkiOiAiZjk3MmQ2OWI0NzNjNjkxY2Y5ZTA3ZmNlMGQwMzMzZTNkMzc1",
    "MThlOGFlNjQ2YTRkMWVhMzM4OGU3NmNhZWYwMiIsCiAgICAgICJmb3JtYWxfbnVwbGFuX3Byb2Nlc3Nvcl92My5weSI6ICI0NWUxMzEzYjYzM2RlOThlYzAz",
    "ZGQxNWM3MTdhNzJkZDI1MDkyYWE1YWRlM2UzOTVlNmQxNWZkM2VjZTdhZTdjIiwKICAgICAgImZvcm1hbF9udXBsYW5fc291cmNlX3YzLnB5IjogIjg4MTY3",
    "MDM3ODNmNzFiMjRhMDA5MGYyYWQ4NmJlZGEyYTE0M2I5MzZjNDhhNWNiM2Q0NDVjMWU1NDQ2NDA2MWMiLAogICAgICAiZm9ybWFsX251cGxhbl9zcWxfdjMu",
    "cHkiOiAiYmIxMzc3OGFhYTlkYjhjZGZiZTEwNmU3YmJjYjdiNjUwMjNmYTU1Mzc4OTU2NTZjN2FiYjA4NGE3NDVhNGQwMyIsCiAgICAgICJmb3JtYWxfdGlt",
    "ZV9ncmlkX3YzLnB5IjogIjc4ZGUwZTUyNjhjM2Q1NmVkYWVmYWRkYmIxNjM1MzFlZjM1MDEwNGQ2YzIwZmM4NDQyYjNjNzdhZmFmYTI1MzgiCiAgICB9CiAg",
    "fSwKICAicm9sZV9mcmVlemUiOiB7CiAgICAic2hhMjU2IjogImUzNDUwYTBjYTFiYTQ5ZDc0YzhiZDFlYzVjNGIzMDc1MWQyODA3ZGU4OWQzODI3MGQ3ZTA3",
    "Y2ZlZTc5NDQzOTIiCiAgfSwKICAic2NoZW1hIjogInNraWxsZm9ybWVyX2ZpcnN0X2QwX2xvYWRlcl9jaGVja19jb250cm9sX3BvbGljeV92MSIKfQo=",
))
EXPECTED = {
    "request": "d1ea06487e1fe718d2e08b1976e2e324745f8653dfe60c10dbbaebfad245f7ef",
    "policy": "76d220eb4605de21354701a95dc2b1faa00bf14c56d4f3a7ffc0982aa5e8fd53",
    "freeze": "e3450a0ca1ba49d74c8bd1ec5c4b30751d2807de89d38270d7e07cfee7944392",
    "parents": "ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca",
    "contract": "7889bf9af8e8760266f991658c8479226a122c2e30ef2feb7cc7ad66bf674354",
}
PATHS = {
    "freeze": WORK / "code/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/ROLE_FREEZE_RECORD_RUN03_20261028_224554.json",
    "parents": WORK / "code/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/parents.csv",
    "contract": WORK / "code/aris-handoff/idea-stage/docs/research_contract.md",
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_plain(path, expected, maximum):
    info = os.lstat(path)
    if not stat.S_ISREG(info.st_mode) or stat.S_ISLNK(info.st_mode) or info.st_nlink != 1:
        raise RuntimeError("control is not a single-link plain file: " + str(path))
    if info.st_size > maximum:
        raise RuntimeError("control exceeds size limit: " + str(path))
    data = path.read_bytes()
    if len(data) != info.st_size or digest(data) != expected:
        raise RuntimeError("control bytes differ: " + str(path))
    return data


def scalar(value):
    return value.item() if isinstance(value, np.generic) else value


def array_stats(array):
    values = np.asarray(array)
    row = {"shape": list(values.shape), "dtype": str(values.dtype), "elements": int(values.size)}
    if values.dtype.kind in "fiu":
        if values.dtype.kind == "f":
            finite = np.isfinite(values)
            row["nan"] = int(np.isnan(values).sum())
            row["posinf"] = int(np.isposinf(values).sum())
            row["neginf"] = int(np.isneginf(values).sum())
            selected = values[finite]
        else:
            row.update({"nan": 0, "posinf": 0, "neginf": 0})
            selected = values.reshape(-1)
        row["min"] = scalar(selected.min()) if selected.size else None
        row["max"] = scalar(selected.max()) if selected.size else None
    elif values.dtype.kind == "b":
        row.update({"nan": 0, "posinf": 0, "neginf": 0,
                    "min": bool(values.min()) if values.size else None,
                    "max": bool(values.max()) if values.size else None,
                    "true": int(values.sum()),
                    "valid_ratio": float(values.mean()) if values.size else None})
    else:
        encoded = "\n".join(sorted(str(item) for item in values.reshape(-1))).encode("utf-8")
        row.update({"nan": None, "posinf": None, "neginf": None,
                    "min": None, "max": None,
                    "unique": int(np.unique(values).size),
                    "sorted_values_sha256": digest(encoded)})
    return row


request_data = base64.b64decode(REQUEST_B64, validate=True)
policy_data = base64.b64decode(POLICY_B64, validate=True)
if digest(request_data) != EXPECTED["request"] or digest(policy_data) != EXPECTED["policy"]:
    raise RuntimeError("embedded request/policy SHA-256 differs")
control_data = {"request": request_data, "policy": policy_data}
for name, path in PATHS.items():
    control_data[name] = read_plain(path, EXPECTED[name], 8 << 20)
control_hashes = dict(EXPECTED)

inputs = loader.InputSequence(control_data, control_hashes, role="D0",
                              authorization_key="formal_data_extraction")
try:
    targets = loader.load_targets(control_data, control_hashes, role="D0",
                                  authorization_key="formal_data_extraction", inputs=inputs)
    inputs.recheck()
    input_fields = {name: array_stats(array) for name, array in inputs._groups[0].items()}
    target_root, target_manifest = loader.authenticated_manifest(
        control_data, control_hashes, role="D0", authorization_key="formal_data_extraction", kind="targets")
    target_arrays, _ = load_group(target_root / target_manifest["parents"][0]["directory"],
                                  target_manifest["parents"][0]["files"], "targets")
    if not np.array_equal(targets, target_arrays["xy"]):
        raise RuntimeError("loader target return differs from verified stored xy")
    target_fields = {name: array_stats(array) for name, array in target_arrays.items()}
    report = {
        "schema": "skillformer_first_d0_loader_numeric_report_v1",
        "role": "D0",
        "parents": 1,
        "records": len(inputs),
        "input_record_ids": len(inputs.record_ids),
        "target_records": int(targets.shape[0]),
        "target_return_shape": list(targets.shape),
        "target_return_dtype": str(targets.dtype),
        "input_fields": input_fields,
        "target_fields": target_fields,
        "agent_mask_valid_ratio": input_fields["agent_valid_mask"]["valid_ratio"],
        "map_mask_valid_ratio": input_fields["map_valid_mask"]["valid_ratio"],
        "nan_total": sum(item["nan"] or 0 for item in list(input_fields.values()) + list(target_fields.values())),
        "posinf_total": sum(item["posinf"] or 0 for item in list(input_fields.values()) + list(target_fields.values())),
        "neginf_total": sum(item["neginf"] or 0 for item in list(input_fields.values()) + list(target_fields.values())),
        "time_validation_pass": True,
        "loader_completion_gate_pass": True,
        "loader_recheck_pass": True,
        "inputs_targets_record_alignment_pass": len(inputs) == int(targets.shape[0]),
        "request_sha256": EXPECTED["request"],
        "policy_sha256": EXPECTED["policy"],
        "loader_sha256": "fad526dd182859e6d8b64a95b4ff10d08fc3977329372cb929aa4da54893e5c2",
        "no_model_execution": True,
        "no_error_metric": True,
        "no_scientific_analysis": True,
        "server_write": False,
        "gpu_used": False,
        "identifier_min_max_withheld": True,
        "identifier_note": "string identifiers report count and digest, not raw extrema",
    }
    sys.stdout.buffer.write(json.dumps(report, sort_keys=True, separators=(",", ":"),
                                       ensure_ascii=False, allow_nan=False).encode("utf-8") + b"\n")
finally:
    inputs.close()
PY
