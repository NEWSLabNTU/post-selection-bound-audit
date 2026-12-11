nvidia-smi
# CL674 (DISPATCH_CL674_WOMD_SCENE_STORE_SURVEY section 1 + user ruling 2026-11-27 cl674 scope): read-only, one-level names only.
# Directories named: the two roots, converted_v1 (dispatch), converted_v2 (user ruling), formal_v1/converted (dispatch). No recursion,
# no file opened, no du, nothing written. Entry type comes from the directory listing itself (no symlink followed). Then df of /mnt/evo.
python3 -B - <<'PY'
import datetime, json, os

DIRS = ('/mnt/evo/thsxw/womd_train', '/mnt/evo/thsxw/womd_train/converted_v1', '/mnt/evo/thsxw/womd_train/converted_v2',
        '/mnt/evo/thsxw/womd_eval/formal_v1', '/mnt/evo/thsxw/womd_eval/formal_v1/converted')


def kind(entry):
    if entry.is_symlink():
        return 'symlink'
    if entry.is_dir(follow_symlinks=False):
        return 'dir'
    if entry.is_file(follow_symlinks=False):
        return 'file'
    return 'other'


for path in DIRS:
    started = datetime.datetime.now().astimezone().isoformat()
    try:
        with os.scandir(path) as listing:
            names = sorted((entry.name, kind(entry)) for entry in listing)
    except FileNotFoundError:
        print('CL674_MISSING ' + json.dumps(dict(dir=path, time=started)))
        continue
    except OSError as exc:
        print('CL674_ERROR ' + json.dumps(dict(dir=path, time=started, error='%s: %s' % (type(exc).__name__, exc))))
        continue
    print('CL674_DIR ' + json.dumps(dict(dir=path, time=started, count=len(names), entries=[dict(name=n, kind=k) for n, k in names])))
print('CL674_DF_BEGIN ' + datetime.datetime.now().astimezone().isoformat())
PY
df -B1 /mnt/evo
echo "CL674_DF_END"
echo "=== end"
