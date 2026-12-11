import os, json, pathlib, time
out = pathlib.Path('/root/autodl-tmp/column_list_v2')
out.mkdir(exist_ok=False)
print('CREATED_REMOTE_OUTPUT', str(out))
records = []
for root in ['/root/autodl-tmp', '/root']:
    for p in sorted(pathlib.Path(root).iterdir()):
        if p.name.startswith('.'):
            continue
        s = p.lstat()
        records.append({'path':str(p),'directory':p.is_dir(),'size':s.st_size,'mtime_ns':s.st_mtime_ns})
print(json.dumps(records, ensure_ascii=False, indent=2))
(out / '00_directory_locator.json').write_text(json.dumps(records, indent=2))
