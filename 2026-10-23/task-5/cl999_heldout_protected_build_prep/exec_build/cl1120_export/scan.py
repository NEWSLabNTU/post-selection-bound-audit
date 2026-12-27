"""Codex input scan for this session. No response bodies or data rows."""
from pathlib import Path
import json,re,sys,hashlib
root=Path(__file__).resolve().parent
t=Path(sys.argv[1])
cmd=re.compile(r'(?i)(?<![\w-])(?:rm|rmdir|del|erase|mv|remove-item|move-item|clear-content|stop-process|kill|pkill|sudo|shutdown|reboot|unlink|rmtree|truncate|git\s+(?:clean|reset|push))\b|(?:^|\s)>{1,2}\s*(?!&)')
files=re.compile(r'[\w.*-]+\.(?:py|ps1|sh(?:\.in)?|md|txt|jsonl?|tsv\.gz|diff)\b',re.I)
def sha(b): return hashlib.sha256(b).hexdigest()
def row(tag,x):
    print(tag,sha(x.encode()),'tokens',','.join(sorted(set(files.findall(x)))) or '-','review',cmd.findall(x) or '-')
print('Codex tool inputs only, through this scan invocation. Literal filename tokens and destructive operation candidates. Excludes outputs, model text, implicit reads and later packaging.')
print(t.name)
count=0
for i,line in enumerate(t.read_bytes().splitlines(),1):
    e=json.loads(line)
    p=e.get('payload',{})
    if e['type']=='response_item' and p.get('type') in ('custom_tool_call','function_call'):
        count+=1
        row('line %d %s'%(i,p['name']),p.get('input',p.get('arguments','')))
print('calls',count,'last line',i)
log=root.parents[2]/'cl131_post_seed2_tools/phase_b/ssh_log/7364_10.4.42.243'
for f in (log/'request.txt',root/'check.py'):
    row(f.name,f.read_text(encoding='utf-8'))
print('Current PC evidence. Relative to cl1120_export or SSH 7364.')
for base in (root,root/'records',log):
    for f in sorted(base.iterdir()):
        if f.is_file() and not f.name.startswith('scan_output'):
            b=f.read_bytes()
            print(base.name+'/'+f.name, '1-'+str(len(b.splitlines())) if b else 'empty',sha(b))
