"""Read only IDE metadata and VAE-named coverage files at specifically referenced locations."""
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import xml.etree.ElementTree as ET

ROOT = Path('/home/thsxw/real-Skillformer-master/real-Skillformer-master')
PRIVATE = re.compile(r'password|passwd|secret|api[_-]?key|bearer|access[_-]?token', re.I)
report = {'root': str(ROOT), 'ide_references': [], 'coverage_directories': [],
          'matching_coverage_files': [], 'errors': [], 'training': False,
          'model_forward': False, 'file_writes': False, 'pickle_loaded': False}

for name in ('workspace.xml', 'misc.xml'):
    path = ROOT / '.idea' / name
    data = path.read_bytes()
    tree = ET.fromstring(data)
    result = {'path': str(path), 'sha256': hashlib.sha256(data).hexdigest(), 'vae_options': [], 'coverage_suite': []}
    for node in tree.iter('configuration'):
        if node.get('name') != 'train_VAE':
            continue
        for option in node.findall('option'):
            if option.get('name') in ('SDK_NAME', 'IS_MODULE_SDK', 'WORKING_DIRECTORY', 'SCRIPT_NAME', 'PARAMETERS', 'MODULE_MODE'):
                result['vae_options'].append({k: '[sensitive text omitted]' if PRIVATE.search(v) else v for k,v in option.attrib.items()})
    for node in tree.iter('SUITE'):
        if 'train_vae' in str(node.attrib).lower():
            result['coverage_suite'].append({k:v for k,v in node.attrib.items() if k in ('FILE_PATH','NAME','MODIFIED','SOURCE_PROVIDER','RUNNER','WORKING_DIRECTORY')})
    report['ide_references'].append(result)

candidates = [ROOT/'coverage', ROOT/'.idea/coverage']
for home in (Path('/home/thsxw'), Path('/home/test')):
    for cache in (home/'.cache/JetBrains', home/'.cache/jetbrains'):
        try:
            if cache.is_dir():
                candidates.extend(p/'coverage' for p in cache.iterdir() if p.is_dir())
        except OSError as error:
            report['errors'].append({'path':str(cache),'error':type(error).__name__})
    try:
        candidates.extend(p/'system/coverage' for p in home.glob('.PyCharm*') if p.is_dir())
    except OSError as error:
        report['errors'].append({'path':str(home),'error':type(error).__name__})

for folder in dict.fromkeys(candidates):
    fact = {'path': str(folder), 'exists': folder.is_dir(), 'files_examined': 0}
    report['coverage_directories'].append(fact)
    if not folder.is_dir():
        continue
    for path in folder.iterdir():
        if not path.is_file():
            continue
        fact['files_examined'] += 1
        if 'vae' not in path.name.lower() or path.stat().st_size > 10_000_000:
            continue
        data = path.read_bytes()
        item = {'path':str(path),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
        if data.startswith(b'SQLite format 3\0'):
            try:
                db = sqlite3.connect(path.as_uri()+'?mode=ro&immutable=1',uri=True)
                tables = [x[0] for x in db.execute("SELECT name FROM sqlite_master WHERE type='table'")]
                item['tables'] = tables
                if 'meta' in tables:
                    item['meta'] = [{'key':k,'value':'[sensitive text omitted]' if PRIVATE.search(str(v)) else str(v)[:1000]}
                                    for k,v in db.execute("SELECT key,value FROM meta WHERE key IN ('version','when','has_arcs','sys_argv')")]
                if 'file' in tables:
                    item['vae_source_files'] = [{'id':i,'path':p} for i,p in db.execute("SELECT id,path FROM file WHERE lower(path) LIKE '%train_vae.py'")]
                db.close()
            except sqlite3.Error as error:
                item['error'] = type(error).__name__
        else:
            item['interpreted'] = False
        report['matching_coverage_files'].append(item)

print(json.dumps(report,ensure_ascii=True,indent=2))
