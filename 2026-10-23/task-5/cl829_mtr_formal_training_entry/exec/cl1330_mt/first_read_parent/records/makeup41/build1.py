"""build1.py <new folder> <parts.json> <seeds, comma> <gates> [kinds ...]: one build, its time, size and a digest per file (relative names)."""
import hashlib, json, sys, time
from pathlib import Path
Q = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Q / 'rehearsal'))
import makeup41
t = time.time()
folder = Path(sys.argv[1]).resolve()
parts = makeup41.build(folder, seeds=tuple(map(int, sys.argv[3].split(','))), gates=sys.argv[4], kinds=tuple(sys.argv[5:]))
files = {p.relative_to(folder).as_posix(): (hashlib.sha256(p.read_bytes()).hexdigest(), p.stat().st_size) for p in sorted(folder.rglob('*')) if p.is_file()}
Path(sys.argv[2]).write_text(json.dumps(dict(folder=str(folder), parts=parts, files={k: v[0] for k, v in files.items()}), indent=1, sort_keys=True), 'utf-8', newline='\n')
print('files %d, MB %.1f, seconds %.1f, counts %s' % (len(files), sum(v[1] for v in files.values()) / 1e6, time.time() - t, parts['counts']))
