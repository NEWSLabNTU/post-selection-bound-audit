"""Read-only Windows PyCharm terminal metadata/log lookup; no IDE state modifications."""
import gzip
import hashlib
import json
import os
from pathlib import Path
import re

OUT=Path(__file__).resolve().parent
ROOTS=[Path('C:/Users/12254/AppData/Local/JetBrains/PyCharm2025.1'),Path('C:/Users/12254/AppData/Roaming/JetBrains')]
TERMS=re.compile(r'train_VAE|z_stats|ego_trajs|trajectory_vae|train_wf|real[-_]Skillformer',re.I)
PRIVATE=re.compile(r'password|passwd|secret|api[_-]?key|bearer|access[_-]?token',re.I)
PRUNE=re.compile(r'^(?:index|indices|caches|plugins|jbr|node_modules|LocalHistory|python_stubs|\.git)$',re.I)
report={'roots':[],'candidate_files':[],'matches':[],'read_files':[],'errors':[],
        'terminal_commands_executed':False,'ide_state_written':False,'training':False,'model_forward':False}

for root in ROOTS:
    report['roots'].append({'path':root.as_posix(),'exists':root.is_dir()})
    if not root.is_dir():continue
    for base,dirs,files in os.walk(root,followlinks=False):
        relative=Path(base).relative_to(root)
        dirs[:]=[d for d in dirs if not PRUNE.search(d)] if len(relative.parts)<5 else []
        for name in files:
            path=Path(base,name)
            rel=path.relative_to(root).as_posix()
            lower=rel.lower()
            if name in ('.port','.token') or PRIVATE.search(name):continue
            terminal='terminal' in lower or (name.lower().startswith('idea.log') and '/log/' in '/'+lower)
            if not terminal:continue
            try:
                if path.is_symlink():continue
                size=path.stat().st_size
                report['candidate_files'].append({'path':path.as_posix(),'bytes':size})
                if size>20_000_000:
                    report['errors'].append({'path':path.as_posix(),'error':'over 20MB; not read'})
                    continue
                if path.suffix.lower() not in ('.xml','.json','.txt','.log','.history','.bash_history','.gz') and not name.lower().startswith('idea.log'):
                    continue
                raw=path.read_bytes()
                text=(gzip.decompress(raw) if path.suffix.lower()=='.gz' else raw).decode('utf-8',errors='replace')
                fact={'path':path.as_posix(),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
                report['read_files'].append(fact)
                lines=[{'line':n,'text':'[sensitive text omitted]' if PRIVATE.search(line) else (line.split('diff_envs=',1)[0]+'diff_envs=[omitted]' if 'diff_envs=' in line else line)[:1200]}
                       for n,line in enumerate(text.splitlines(),1) if TERMS.search(line)][:200]
                if lines:
                    date_matches=re.findall(r'(?m)^(20\d\d-\d\d-\d\d \d\d:\d\d:\d\d)',text)
                    report['matches'].append({**fact,'matching_lines':lines,
                                              'first_log_datetime':date_matches[0] if date_matches else None,
                                              'last_log_datetime':date_matches[-1] if date_matches else None})
            except (OSError,EOFError) as error:
                report['errors'].append({'path':path.as_posix(),'error':type(error).__name__})

(OUT/'PYCHARM_TERMINAL_PROBE.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'candidate_files':len(report['candidate_files']),'files_read':len(report['read_files']),
                  'matching_files':len(report['matches']),'errors':report['errors']},ensure_ascii=True))
