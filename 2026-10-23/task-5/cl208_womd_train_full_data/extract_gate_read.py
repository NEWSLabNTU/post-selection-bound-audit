import pathlib,json
P=pathlib.Path(__file__).resolve().parent
log=sorted((P/'phase_b/ssh_log').glob('*_10.4.42.241'))[-1]
out=P/'aggregate_reads'/log.name;out.mkdir(parents=True,exist_ok=False)
hashes={}
for line in (log/'stdout.txt').read_text(encoding='utf-8').splitlines():
    if line.startswith('AGGREGATE_JSON '):
        row=json.loads(line[len('AGGREGATE_JSON '):]);(out/row['name']).write_text(json.dumps(row['value'],indent=2),encoding='utf-8');hashes[row['name']]=row['remote_sha256']
        if row['name'] in ['determinism_00008.json','pipeline_exit.json','writer_stop.json']:print(row['name'],json.dumps(row['value'],ensure_ascii=True))
        if row['name']=='pilot_result.json':print('COUNTS',json.dumps({k:row['value'][k] for k in ['scenarios','samples','preprocess_skipped','cache_bytes','identity_manifest_sha256']}))
    elif line.startswith('STORAGE_JSON '):
        value=json.loads(line[len('STORAGE_JSON '):]);(out/'storage.json').write_text(json.dumps(value,indent=2),encoding='utf-8');print('STORAGE',json.dumps(value))
    elif line.startswith('ERROR_TAIL '):print(line)
(out/'remote_sha256.json').write_text(json.dumps(hashes,indent=2),encoding='utf-8')
print('READ_DIR',str(out))
