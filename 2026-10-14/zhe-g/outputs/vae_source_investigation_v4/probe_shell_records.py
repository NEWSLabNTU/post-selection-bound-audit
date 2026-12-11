"""Read-only PyCharm/WSL shell-history and recorded-terminal-output investigation."""
import hashlib
import json
import os
from pathlib import Path
import pwd
import re
import shlex
import xml.etree.ElementTree as ET

OUTER = Path('/home/thsxw/real-Skillformer-master')
INNER = OUTER / 'real-Skillformer-master'
ACTUAL_HOME = Path(pwd.getpwuid(os.getuid()).pw_dir)
HOMES = list(dict.fromkeys((ACTUAL_HOME, Path('/home/thsxw'), Path('/home/test'))))
TERMS = re.compile(r'vae|z_stats|ego_trajs|train_wf|latent_(?:mean|std|stat)', re.I)
PRIVATE = re.compile(r'password|passwd|secret|api[_-]?key|bearer|access[_-]?token', re.I)
SETTINGS = re.compile(r'HISTFILE|HISTSIZE|HISTCONTROL|HISTIGNORE|SAVEHIST|histappend|PROMPT_COMMAND.*history', re.I)
report = {'actual_home': str(ACTUAL_HOME), 'shell_settings': [], 'history_files': [],
          'output_logs': [], 'terminal_ide_components': [], 'missing_candidates': [],
          'errors': [], 'source_files_read': [], 'shell_profiles_executed': False,
          'history_commands_executed': False, 'history_files_rewritten': False,
          'training': False, 'model_forward': False, 'file_writes': False}


def fact(path, data):
    result = {'path': str(path), 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
    report['source_files_read'].append(result)
    return result


def hits(text, pattern=TERMS):
    return [{'line': n, 'text': '[sensitive text omitted]' if PRIVATE.search(line) else line[:1000]}
            for n,line in enumerate(text.splitlines(),1) if pattern.search(line)][:150]


histories = []
for home in HOMES:
    if not home.is_dir():
        report['missing_candidates'].append(str(home))
        continue
    for name in ('.bashrc','.bash_profile','.profile','.zshrc','.zprofile','.config/fish/config.fish'):
        path = home / name
        if not path.is_file():
            continue
        try:
            data = path.read_bytes()
            text = data.decode('utf-8',errors='replace')
            item = fact(path,data)
            settings = hits(text,SETTINGS)
            report['shell_settings'].append({**item,'matching_settings':settings})
            for line in text.splitlines():
                match = re.match(r'^\s*(?:export\s+)?HISTFILE\s*=\s*(.*?)\s*(?:#.*)?$',line)
                if not match:
                    continue
                value=match.group(1).strip().strip('"\'')
                if any(x in value for x in ('`','$(',';','|','&')):
                    continue
                value=value.replace('${HOME}',str(home)).replace('$HOME',str(home))
                if '$' in value:
                    continue
                candidate=Path(value.replace('~/',str(home)+'/'))
                if candidate.is_absolute() and (str(candidate).startswith(str(home)+'/') or str(candidate).startswith(str(OUTER)+'/')):
                    histories.append(candidate)
        except OSError as error:
            report['errors'].append({'path':str(path),'error':type(error).__name__})
    histories.extend(home/name for name in ('.bash_history','.zsh_history','.python_history','.terminal_history','.local/share/fish/fish_history','.local/share/bash/history','.local/state/bash/history'))
    for pattern in ('.bash_history*','.zsh_history*','.terminal_history*'):
        histories.extend(home.glob(pattern))

for path in dict.fromkeys(histories):
    try:
        if not path.is_file():
            report['missing_candidates'].append(str(path))
            continue
        if path.stat().st_size>20_000_000:
            report['errors'].append({'path':str(path),'error':'history exceeds 20MB; not read'})
            continue
        before=path.stat()
        data=path.read_bytes()
        text=data.decode('utf-8',errors='replace')
        stamps=[int(x[1:]) for x in text.splitlines() if re.fullmatch(r'#[0-9]{10,}',x)]
        item={**fact(path,data),'lines':len(text.splitlines()),'matches':hits(text),
              'bash_timestamp_count':len(stamps),'first_bash_timestamp':stamps[0] if stamps else None,
              'last_bash_timestamp':stamps[-1] if stamps else None}
        after=path.stat()
        item['size_mtime_unchanged']=before.st_size==after.st_size and before.st_mtime_ns==after.st_mtime_ns
        report['history_files'].append(item)
    except OSError as error:
        report['errors'].append({'path':str(path),'error':type(error).__name__})

for base in dict.fromkeys([*HOMES,OUTER,INNER,OUTER/'logs',INNER/'logs',OUTER/'log',INNER/'log']):
    try:
        if not base.is_dir():
            continue
        for path in base.iterdir():
            name=path.name.lower()
            if not path.is_file() or path.is_symlink():
                continue
            if not (name=='nohup.out' or name.startswith('typescript') or (re.search(r'vae|z_stats|train_wf',name) and path.suffix.lower() in ('.log','.out','.err','.txt'))):
                continue
            if path.stat().st_size>20_000_000:
                report['errors'].append({'path':str(path),'error':'output log exceeds 20MB; not read'})
                continue
            data=path.read_bytes()
            report['output_logs'].append({**fact(path,data),'matching_lines':hits(data.decode('utf-8',errors='replace'))})
    except OSError as error:
        report['errors'].append({'path':str(base),'error':type(error).__name__})

for base in (OUTER,INNER):
    path=base/'.idea/workspace.xml'
    if not path.is_file():
        continue
    data=path.read_bytes()
    tree=ET.fromstring(data)
    components=[]
    for node in tree.findall('component'):
        if 'terminal' not in node.get('name','').lower():
            continue
        encoded=ET.tostring(node,encoding='unicode')
        components.append({'component':node.get('name'),'related_lines_only':hits(encoded, re.compile(r'history|working|starting|directory|session|shell|terminal|vae|z_stats',re.I))})
    report['terminal_ide_components'].append({**fact(path,data),'components':components})

print(json.dumps(report,ensure_ascii=True,indent=2))
