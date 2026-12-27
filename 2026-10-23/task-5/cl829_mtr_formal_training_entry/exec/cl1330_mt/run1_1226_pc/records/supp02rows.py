from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

say('Scope: PC static source lookup for SUPP02 L14. No results, records from a run, shared log or connection. All references below are declarations in the release source only.')
manifest=home/'RELEASE.json'
b=manifest.read_bytes()
ck('PC reference',sha(b),'c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9')
terms=re.compile(r'S_?donor|donor_choice|\.totals\b|[.](?:get|pop)\(.totals|\btotals\s*=|def cl197_bootstrap|def total_with_action|def (?:select_s|select_joint3)\(|[.]COLUMNS|^COLUMNS\s*=|F_acted|[.]receive_primary_once|MTR_F_(?:MAIN|SUPPLEMENT|STATISTICS)_PRIVATE')
paths=[]
for k,h in json.loads(b)['code'].items():
    if not k.endswith('.py'):continue
    fn=mt/'first_read_two_kept/code'/k
    lines=fn.read_text('utf-8-sig').splitlines()
    paths.append(fn)
    hits=[(i,s) for i,s in enumerate(lines,1) if terms.search(s)]
    say('source premise 2' if hits or k in ('fields31.py','fit29/dual.py','paper29.py','fit29/fitted24.py') else 'background',fn,len(hits))
    for i,s in hits:say('ref',k,i,s)
ck('source files in PC manifest per supp02pc',len(paths),74)
say('Scope of Codex command scan: manually transcribed file operations for current SUPP02 handoff of 01a2747b-2e5c-7e52-aacc-9b289c34a491, and original local checking tools. No pagination helper. Not a whole history export.')
say('premise 1 PC carrier26_r2.py after06.sh active07.sh active08.sh close07.sh close08.sh look_all0.sh look_all540.sh shards.sh watch/look41.py WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md RELEASE.json; PC dispatch marker existence only. L160/L161 per preceding handover, not reopened.')
say('premise 2 cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP02_DONOR_ROW.md and matching CLAIMS, PC manifest and sources as above. Research skills background. No site action or ssh record.')
actions='Get-Content -LiteralPath Show-Numbered Select-String Select-Object ForEach-Object Where-Object Get-FileHash Set-Location python -IB records/supp02z.py records/supp02pc.py records/supp02rows.py apply_patch Add File only'
danger=re.compile(r'(?im)(?:^|[\s;|&])(?:remove-item|move-item|clear-content|stop-process|del|rm|rmdir|mv|kill|sudo|ssh|scp|git\s+(?:clean|push|reset))\b|[.](?:remove|unlink|rmdir|rmtree|rename|replace|kill|system|Popen|run)\(')
for name,body in [('transcribed PC command names',actions)]+[(p.name,p.read_text('utf8')) for p in (rec/'supp02z.py',rec/'supp02pc.py',src)]:
    say('tool scope',name,'same-stem .txt exclusive create')
    say('destructive command lexical hits',name,[i for i,s in enumerate(body.splitlines(),1) if danger.search(s)])
say('Uncovered: historical commands and application internals. Manual supplement: no SSH, process signal, replacement, deletion or push. No new scientific acceptance tests.')
ck('after',sha(src.read_bytes()),sys.argv[1])
