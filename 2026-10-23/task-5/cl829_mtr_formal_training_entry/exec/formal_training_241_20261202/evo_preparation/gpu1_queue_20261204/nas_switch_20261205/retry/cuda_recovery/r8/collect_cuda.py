import base64,hashlib,json,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
T5=next(p for p in HERE.parents if (p/'cl131_post_seed2_tools').is_dir())
n=int(sys.argv[1]);log=T5/f'cl131_post_seed2_tools/phase_b/ssh_log/{n:04d}_10.4.42.241'
assert json.loads((log/'meta.json').read_bytes())['rc']==0
raw=(log/'stdout.txt').read_bytes();lines=raw.decode('utf8').splitlines()
dest=HERE/'observed'/str(n);dest.mkdir(parents=True,exist_ok=False);manifest=[]
for line in lines:
    if line.startswith(('CL829_CUDA_FILES ','CL829_CUDA_RUNTIME_FILES ')):
        for item in json.loads(line.split(' ',1)[1]):
            data=base64.b64decode(item.pop('base64'),validate=True)
            assert len(data)==item['bytes'] and hashlib.sha256(data).hexdigest()==item['sha256']
            (dest/item['name']).write_bytes(data);manifest.append(item)
    elif line.startswith('CL829_CUDA_READBACK '):
        value=json.loads(line.split(' ',1)[1]);value.update(ssh_record=str(log),ssh_stdout_sha256=hashlib.sha256(raw).hexdigest(),resources='\n'.join(l for l in lines if not l.startswith('CL829_')))
        (HERE/f'RECOVERY_READBACK_{n}.json').write_bytes((json.dumps(value,indent=2,sort_keys=True)+'\n').encode())
        concise={k:value[k] for k in ('observed_utc','launch','first_step','last_step','step_age_seconds','serial_exit','native_end','all_entry_code_unchanged','config_and_canonical_binding_equal','recovery_events','resources')}
        print(json.dumps(concise,indent=2,sort_keys=True))
(dest/'RETURNED_FILES.json').write_bytes((json.dumps({'ssh_record':str(log),'files':manifest},indent=2,sort_keys=True)+'\n').encode())
print('returned_files',len(manifest))
