nvidia-smi
# CL667 step 1 (DISPATCH_CL667_241_WOMD_WINDOW_COUNTS_r2, sections 1-2): read-only, one sequential read of each of the three named
# files under /mnt/evo/thsxw/womd_eval/formal_v1. No listing, no search, no other file opened, nothing written on 241.
# Prints file facts and a per-row projection (field names, counts, list lengths, sha256 of scenario_id); no object lists, no raw IDs.
python3 -B - <<'PY'
import datetime, hashlib, json, os

ROOT = '/mnt/evo/thsxw/womd_eval/formal_v1'
NAMES = ('stage0/windows.jsonl', 'EXCLUDED_INPUT_WINDOWS.jsonl', 'INPUT_SUMMARY.json')


def now():
    return datetime.datetime.now().astimezone().isoformat()


def emit(tag, item):
    print(tag + ' ' + json.dumps(item, sort_keys=True, ensure_ascii=True))


for name in NAMES:
    path = os.path.join(ROOT, name)
    if not os.path.isfile(path):
        emit('CL667_MISSING', dict(file=name, time=now()))
        continue
    stat = os.stat(path)
    started = now()
    with open(path, 'rb') as stream:
        data = stream.read()
    emit('CL667_FILE', dict(file=name, read_start=started, read_end=now(), bytes=len(data), stat_size=stat.st_size,
                            mtime=datetime.datetime.fromtimestamp(stat.st_mtime).astimezone().isoformat(),
                            sha256=hashlib.sha256(data).hexdigest(), newline_count=data.count(b'\n'),
                            ends_with_newline=data.endswith(b'\n')))
    if name == 'INPUT_SUMMARY.json':
        emit('CL667_SUMMARY', json.loads(data.decode('utf-8')))
        continue
    tag = 'CL667_W' if name.startswith('stage0/') else 'CL667_X'
    rows = data.split(b'\n')
    if rows and rows[-1] == b'':
        rows = rows[:-1]
    for index, raw in enumerate(rows):
        try:
            row = json.loads(raw)
        except ValueError as exc:
            emit('CL667_BAD', dict(file=name, row=index, error=str(exc)[:200]))
            continue
        item = dict(row=index, keys=sorted(row), superset_index=row.get('superset_index'),
                    scenario_sha256=hashlib.sha256(str(row['scenario_id']).encode()).hexdigest() if 'scenario_id' in row else None)
        if tag == 'CL667_W':
            item.update(N=row.get('N'), L=row.get('L'), context_occupancy=row.get('context_occupancy'),
                        len_context=len(row['context']) if isinstance(row.get('context'), list) else None,
                        len_outside=len(row['outside']) if isinstance(row.get('outside'), list) else None)
        else:
            item.update({key: row[key] for key in ('exception_type', 'message', 'file', 'line', 'function') if key in row})
        emit(tag, item)
emit('CL667_END', dict(time=now()))
PY
echo "=== end"
