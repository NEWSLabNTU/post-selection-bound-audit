import json,pathlib,sys
P=pathlib.Path(__file__).resolve().parent
log=sorted((P/'phase_b/ssh_log').glob('*_10.4.42.241'))[-1]
out=P/'aggregate_reads'/log.name
out.mkdir(parents=True,exist_ok=False)
hashes={}
for line in (log/'stdout.txt').read_text(encoding='utf-8').splitlines():
    if line.startswith('AGGREGATE_JSON '):
        row=json.loads(line[len('AGGREGATE_JSON '):]); dst=out/row['name']; dst.parent.mkdir(parents=True,exist_ok=True)
        dst.write_text(json.dumps(row['value'],indent=2,ensure_ascii=True),encoding='utf-8')
        hashes[row['name']]=row['sha256']
        if row['name'] in ['raw_verification.json','pipeline_exit.json','writer_stop.json']:
            print(row['name'],json.dumps(row['value'],ensure_ascii=True))
        elif row['name']=='pilot_result.json':
            print(row['name'],json.dumps({k:row['value'][k] for k in ['status','scenarios','samples','preprocess_skipped','cache_bytes','conversion_seconds','native_write_seconds','reader_seconds']},ensure_ascii=True))
    elif line.startswith('STORAGE_JSON '):
        data=json.loads(line[len('STORAGE_JSON '):]); (out/'storage.json').write_text(json.dumps(data,indent=2),encoding='utf-8'); print('STORAGE',json.dumps(data))
    elif line.startswith(('PROGRESS ','RAW_CHECK_COUNTS ','PIPELINE_STDERR_TAIL ','RAW_VERIFY_STDERR ')):
        print(line)
(out/'remote_aggregate_sha256.json').write_text(json.dumps(hashes,indent=2),encoding='utf-8')
print('EVIDENCE_DIR',str(out))
