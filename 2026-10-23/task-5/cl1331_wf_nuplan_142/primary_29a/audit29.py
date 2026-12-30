"""Review the current P09 recorded operations and pins. No live probes."""
import ast
from hashlib import sha256
from pathlib import Path
import contextlib
import json
import re
import traceback

D = Path(__file__).resolve().parent
T = D.parents[1]
R = D/'records'


def eq(label, got, want):
    print(label,'observed',got,'expected',want,flush=True)
    if got != want:
        raise AssertionError(label)


def sha(p):
    return sha256(p.read_bytes()).hexdigest()


def main():
    snapshot = R/'commands_29a.json'
    eq('tool record',sha(snapshot),'a97d6487feccd8b1f1b69a1be9ea4c5287e1ddb01cee1f458c95f2ab3455829a')
    log = json.loads(snapshot.read_bytes())
    print(log['source'])
    heads = re.compile(r'(?i)(?:^|[;\n|&{])\s*(sudo|rm|rmdir|del|remove-item|move-item|mv|erase|rd|rename-item|clear-content|set-content|copy-item|taskkill|kill|stop-process|ssh|scp|sftp|curl|invoke-webrequest|invoke-expression|git\s+(?:reset|clean|push|restore))(?=\s|;|$)')
    hits = []
    for event in log['commands']:
        cmd = log['prefixes'][event['p']] + event['cmd']
        hits += [(event['n'],m.group(1)) for m in heads.finditer(cmd)]
        eq('command exit '+str(event['n']),event['exit'],0)
    eq('command count',len(log['commands']),40)
    eq('destructive and remote command heads',hits,[])
    for target in log['add']:
        eq('added '+target,(T/target).resolve().is_relative_to(D),True)
    print('No remote command or SSH record in snapshot. Technical coverage: direct heads, explicit new files and five added Python sources. No interpreter/library internals.')
    files = {}
    for entry in log['files']:
        n = int(entry['id'][1:])
        assert entry['path'].startswith('T5\\')
        path = T/entry['path'][3:]
        files[n] = path
        eq(str(n)+' '+entry['role']+' '+entry['path'],sha(path),entry['sha'])
    eq('premise rows',len(files),46)
    for doc,claims in ((501,502),(504,522),(505,506)):
        ls = files[claims].read_text(encoding='utf-8-sig').splitlines()
        eq(str(doc)+' filled sha','draft sha256 after fill: '+sha(files[doc]) in ls,True)
        eq(str(doc)+' receipt',ls[-1],'RESULT: PASS')
    rel = files[509].read_text(encoding='utf-8-sig').splitlines()
    for i,name in enumerate(('research-core','research-analysis')):
        p = Path.home()/'.codex/skills'/name/'SKILL.md'
        eq('工具 §0 '+str(p),name+' '+sha(p),rel[i].strip())
    indirect = json.loads(files[516].read_bytes())
    eq('bound sources',len(indirect),23)
    for name,entry in indirect.items():
        path = T/entry['path']
        eq('前提 §1,2 原加载 '+name+' '+entry['path'],sha(path),entry['sha256'])
    eq('before after 13',files[542].read_bytes()==files[543].read_bytes(),True)
    eq('before count',len(files[542].read_text(encoding='utf8').splitlines()),13)
    for i in (544,545):
        eq(str(i)+' test end',files[i].read_text(encoding='utf8').splitlines()[-1],'RESULT: PASS')
    danger = {'unlink','remove','rmdir','rmtree','rename','kill','killpg','system','move','truncate',
              'send','connect','sendall','execl','execv','popen'}
    calls = []
    for i in range(534,539):
        src = files[i].read_text(encoding='utf8')
        for node in ast.walk(ast.parse(src)):
            if isinstance(node,ast.Call):
                fn = ast.unparse(node.func)
                if fn.rsplit('.',1)[-1] in danger:
                    calls.append((files[i].name,node.lineno,fn))
                if fn in ('exec','subprocess.run','compile') or fn.endswith(('.open','.mkdir','.write')):
                    print('review',files[i].name,node.lineno,fn)
    eq('named destructive and network calls',calls,[])
    variants = {'ok':10, 'lost':4, 'alias':2, 'partial':3, 'foreign':4, 'flip':4}
    for case,count in variants.items():
        names = sorted(p.name for p in (R/'files'/case).iterdir())
        print('前提 §2 new toy only',case,names)
        eq('file count '+case,len(names),count)
    print('No real deployment, authorization, independent historical catalog, physical buffers or server measurements verified. Only the recorded PC calls. Later audit/document operations disclosed separately.')
    print('RESULT: PASS')


if __name__=='__main__':
    with (R/'audit29.txt').open('x',encoding='utf8') as out, contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
        try:
            main()
        except BaseException:
            traceback.print_exc()
            raise
