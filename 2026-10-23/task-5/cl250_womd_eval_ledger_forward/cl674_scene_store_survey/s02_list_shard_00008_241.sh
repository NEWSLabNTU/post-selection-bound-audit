nvidia-smi
# CL674, user ruling 2026-11-27 (RULING_2026-11-27_cl674_v1_rerun.md item 2): read-only, ONE level of
# /mnt/evo/thsxw/womd_train/converted_v2/00008 only. No recursion, no file opened, no du, nothing written.
# Prints every subdirectory name; presence and kind of 'training-00008' and 'cache_v2'; files counted by extension, with names
# printed only for summary/mapping/json/txt/log files (per-scenario file names, which carry scenario IDs, are counted, not printed).
python3 -B - <<'PY'
import collections, datetime, json, os

PATH = '/mnt/evo/thsxw/womd_train/converted_v2/00008'
started = datetime.datetime.now().astimezone().isoformat()
try:
    with os.scandir(PATH) as listing:
        entries = [(e.name, 'symlink' if e.is_symlink() else 'dir' if e.is_dir(follow_symlinks=False)
                    else 'file' if e.is_file(follow_symlinks=False) else 'other') for e in listing]
except OSError as exc:
    print('CL674_S02_ERROR ' + json.dumps(dict(dir=PATH, time=started, error='%s: %s' % (type(exc).__name__, exc))))
    raise SystemExit(0)
kinds = dict(entries)
files = [n for n, k in entries if k == 'file']
shown = sorted(n for n in files if any(t in n for t in ('summary', 'mapping')) or n.endswith(('.json', '.jsonl', '.txt', '.log')))
print('CL674_S02 ' + json.dumps(dict(
    dir=PATH, time=started, entries=len(entries), by_kind=dict(collections.Counter(k for _, k in entries)),
    dirs=sorted(n for n, k in entries if k == 'dir'), symlinks=sorted(n for n, k in entries if k == 'symlink'),
    training_00008=kinds.get('training-00008'), cache_v2=kinds.get('cache_v2'),
    files_by_extension=dict(collections.Counter(os.path.splitext(n)[1] or '(none)' for n in files)),
    files_named=shown, files_not_named=len(files) - len(shown)), sort_keys=True))
PY
echo "=== end"
