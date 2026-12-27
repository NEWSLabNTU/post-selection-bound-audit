"""Scan the Bash/Read calls of my finder agents (and of the main session) for paths outside out/, deletions, moves and recursive reads."""
import json,sys,glob,io,re,os
sys.stdout.reconfigure(encoding='utf-8')
S='C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/872c300e-77fd-4ac5-8c01-f3f32c6c5c7e'
P=[('tmp',r'(?<![\w.])/tmp/|mktemp|\$TMP|AppData'),('homec',r'[Cc]:[/\\]+Users|/c/Users|~/'),('otherD',r'(?:/d/|[Dd]:[/\\]+)Codex[/\\]+(?!2026-10-23[/\\]+task-5[/\\]+cl_mainline_novelty_deep_20261223)[^\s"\']{0,60}'),('rm',r'(?<![\w-])rm\s+-|(?<![\w-])rm\s+\S|os\.remove|unlink|rmtree'),('mv',r'(?<![\w-])mv\s'),('rec',r'grep\s+-[a-zA-Z]*r|grep\s+--recursive|(?<![\w-])find\s+[./\w"$]|rglob|os\.walk|ls\s+-[a-zA-Z]*R'),('up',r'\.\./\.\.|cd\s+\.\.'),('inst',r'pip3?\s+install|npm\s'),('ssh',r'(?<![\w-])(ssh|scp|wsl)(?![\w-])')]
only=sys.argv[1:] 
def scan(p,lab):
    seen=set()
    for l in io.open(p,encoding='utf-8'):
        try: r=json.loads(l)
        except ValueError: continue
        c=(r.get('message') or {}).get('content')
        if not isinstance(c,list): continue
        for x in c:
            if isinstance(x,dict) and x.get('type')=='tool_use' and x['name'] in('Bash','PowerShell','Read','Write','Edit') and x['id'] not in seen:
                seen.add(x['id']); s=x['input'].get('command') or x['input'].get('file_path') or ''
                for n,q in P:
                    if only and n not in only: continue
                    for m in list(re.finditer(q,s))[:1]: print(lab,(r.get('timestamp') or '')[5:16],n,'|',re.sub(r'\s+',' ',s[max(0,m.start()-60):m.end()+90]))
for w,rd in (('wf_d9c50734-08c','r1'),('wf_e9f85919-573','r2'),('wf_a492d50a-e69','r3')):
    for f in sorted(glob.glob(S+'/subagents/workflows/'+w+'/agent-*.jsonl')): scan(f,rd+os.path.basename(f)[6:11])
