import hashlib,json,pathlib,re,subprocess,time
P=pathlib.Path('/mnt/evo/thsxw/womd_train/pilot')
R=pathlib.Path('/mnt/evo/thsxw/womd_train/raw/training')
t=time.monotonic()
manifest=R/'SHA256SUMS_RAW_TRAIN.txt'
assert hashlib.sha256(manifest.read_bytes()).hexdigest()=='a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c'
lst=(P/'TRAIN_SHARDS_v1.txt').read_bytes()
assert hashlib.sha256(lst).hexdigest()=='1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4'
expected=['training.tfrecord-'+x+'-of-01000' for x in lst.decode().splitlines() if re.fullmatch(r'\d{5}',x)]
rows=[x.split(maxsplit=1) for x in manifest.read_text().splitlines()]
names=[x[1].lstrip('*') for x in rows]
assert len(rows)==len(expected)==100 and len(set(names))==100
assert set(names)==set(expected), 'raw filename mismatch'
assert all(re.fullmatch(r'[0-9a-f]{64}',x[0]) for x in rows)
with (P/'raw_sha256_check.txt').open('x') as out:
    rc=subprocess.run(['sha256sum','-c',str(manifest)],cwd=str(R),stdout=out,stderr=subprocess.STDOUT).returncode
result=dict(status='PASS' if rc==0 else 'STOP',returncode=rc,count=100,filenames_match=True,elapsed_seconds=time.monotonic()-t,raw_total_bytes=sum((R/n).stat().st_size for n in names))
(P/'raw_verification.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result),flush=True)
raise SystemExit(rc)
