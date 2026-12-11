"""Read-only state files explicitly associated with the original SF project."""
import hashlib
import json
import os
from pathlib import Path
import re
import xml.etree.ElementTree as ET

OUT=Path(__file__).resolve().parent
FILES=[Path('C:/Users/12254/AppData/Roaming/JetBrains/PyCharm2025.1/workspace/3Gz9GsLIacj4rRXCBvdNEWipAV6.xml'),
       Path('C:/Users/12254/AppData/Roaming/JetBrains/PyCharm2025.1/options/terminal.xml')]
TERMS=re.compile(r'train_VAE|z_stats|ego_trajs|trajectory_vae|train_wf|real[-_]Skillformer',re.I)
PRIVATE=re.compile(r'password|passwd|secret|api[_-]?key|bearer|access[_-]?token',re.I)
report={'files':[],'project_cache_inventory':[],'errors':[],'file_writes':False,'training':False,'model_forward':False}

for path in FILES:
    item={'path':path.as_posix(),'exists':path.is_file()}
    report['files'].append(item)
    if not path.is_file():continue
    raw=path.read_bytes()
    item.update(bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    try:tree=ET.fromstring(raw)
    except ET.ParseError:
        item['parse_error']=True
        continue
    item['terminal_components']=[]
    for component in tree.findall('component'):
        name=component.get('name','')
        if 'terminal' not in name.lower():continue
        fields=[]
        for node in component.iter():
            if node.tag=='option':
                label=node.get('name','')
                value=node.get('value','')
                if not re.search(r'history|working|starting|directory|shell|session|tab',label,re.I) and not TERMS.search(value):continue
                if re.search(r'env|password|secret|token',label,re.I):continue
                fields.append({'name':label,'value':'[sensitive text omitted]' if PRIVATE.search(value) else value[:1200]})
        item['terminal_components'].append({'component':name,'fields':fields})

cache=Path('C:/Users/12254/AppData/Local/JetBrains/PyCharm2025.1/projects/real-skillformer-master.c8645bc4')
if cache.is_dir():
    for base,dirs,files in os.walk(cache,followlinks=False):
        if len(Path(base).relative_to(cache).parts)>=2:dirs[:]=[]
        for name in files:
            path=Path(base,name)
            try:report['project_cache_inventory'].append({'path':path.as_posix(),'bytes':path.stat().st_size})
            except OSError as error:report['errors'].append({'path':path.as_posix(),'error':type(error).__name__})

(OUT/'PYCHARM_PROJECT_STATE.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,ensure_ascii=True))
