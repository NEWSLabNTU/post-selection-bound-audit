set -eu
W=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
H=/home/thsxw
date -Iseconds
findmnt -T "$W" -no SOURCE,FSTYPE
findmnt -T "$H" -no SOURCE,FSTYPE
test "$(findmnt -T "$W" -n -o SOURCE)" = /dev/sda1
test "$(findmnt -T "$H" -n -o SOURCE)" = /dev/nvme1n1p1
nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
ps -p 2166145 -o pid,stat,etime,time,wchan:20
sed -n '64,76p;106,115p' "$W/entry/predict_ledger_243_ndpnet.py"
nice -n 10 ionice -c 2 -n 6 python3 -B - "$W" "$H" <<'PY'
import ast, gzip, hashlib, json, os, sqlite3, statistics, sys, tempfile, time
from pathlib import Path
w,h=map(Path,sys.argv[1:])
src=w/'native_v1'
allrows=[json.loads(s) for s in (src/'windows.jsonl').read_text().splitlines()]
rows=[allrows[(i*len(allrows))//48] for i in range(48)]
schema=next(n.value for n in ast.walk(ast.parse((w/'entry/predict_ledger_243_ndpnet.py').read_text())) if isinstance(n,ast.Constant) and isinstance(n.value,str) and n.value.startswith('CREATE TABLE predictions'))
def rec(f):
    with f.open('rb') as s:
        os.posix_fadvise(s.fileno(),0,0,os.POSIX_FADV_DONTNEED)
def bench_read(root, check):
    files=[root/f'{i:03d}.pb.gz' for i in range(len(rows))]
    for p in files:rec(p)
    t=time.perf_counter()
    data=[p.read_bytes() for p in files]
    read=time.perf_counter()-t
    assert [hashlib.sha256(gzip.decompress(b)).hexdigest() for b in data]==check
    return round(read,6)
def bench_sql(root,rep):
    p=root/f'bench{rep}.sqlite'
    b=bytes(6*60*2*8); sc=bytes(6*8)
    with sqlite3.connect(p) as db:
        db.execute(schema)
        sql='INSERT INTO predictions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)'
        t=time.perf_counter()
        for r in rows:
            db.executemany(sql,(('io_only',20261006,'0'*64,r['window_id'],r['sdc_id'],20,str(k),'[]',None,None,0,b,sc) for k in range(512)))
            db.commit()
        wall=time.perf_counter()-t
        assert db.execute('SELECT count(*) FROM predictions').fetchone()[0]==len(rows)*512
    return round(wall,6)
with tempfile.TemporaryDirectory(prefix='ndp_io_ab_',dir=w/'runtime') as da, tempfile.TemporaryDirectory(prefix='ndp_io_ab_',dir=h) as db:
    dirs={'HDD':Path(da),'NVMe':Path(db)}
    size=0
    for i,r in enumerate(rows):
        data=(src/r['payload']).read_bytes()
        size+=len(data)
        for d in dirs.values():
            with (d/f'{i:03d}.pb.gz').open('xb') as f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())
    timing={k:{'read_s':[],'sqlite_s':[]} for k in dirs}
    for rep,order in enumerate((('HDD','NVMe'),('NVMe','HDD'),('HDD','NVMe'))):
        for k in order:
            timing[k]['read_s'].append(bench_read(dirs[k],[r['payload_sha256'] for r in rows]))
            timing[k]['sqlite_s'].append(bench_sql(dirs[k],rep))
    print('COMPONENTS_ONLY',json.dumps(dict(windows=len(rows),compressed_bytes=size,synthetic_rows_each=len(rows)*512,timing=timing)),flush=True)
dbpath=w/'ledger_ndpnet_20261006/predictions.sqlite'
try:
    with sqlite3.connect(dbpath.as_uri()+'?mode=ro',uri=True,timeout=.20) as db:
        db.execute('BEGIN')
        def present(i):
            return db.execute("SELECT 1 FROM predictions WHERE window_id=? AND action='S0' LIMIT 1",(allrows[i]['window_id'],)).fetchone() is not None
        lo,hi=0,len(allrows)
        while lo<hi:
            m=(lo+hi)//2
            if present(m):lo=m+1
            else:hi=m
        print('COMMITTED_BOUNDARY_IF_ORDERED',lo,len(allrows),'neighbor_left',present(lo-1) if lo else None,'neighbor_right',present(lo) if lo<len(allrows) else None,flush=True)
except sqlite3.Error as e:
    print('COMMITTED_UNAVAILABLE',e,flush=True)
PY
date -Iseconds
