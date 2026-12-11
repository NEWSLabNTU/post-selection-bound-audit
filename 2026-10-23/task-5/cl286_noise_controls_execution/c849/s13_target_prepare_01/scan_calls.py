"""Collect actual invocation records, retaining exact tool arguments and hashes of raw responses."""
from pathlib import Path
import argparse
import hashlib
import json
import re

HERE=Path(__file__).resolve().parent
S=Path("C:/Users/12254/.codex/sessions/2026")
SOURCES={
    "hq":S/"11/24/rollout-2026-11-24T18-17-28-01a20be8-89b2-7193-bcf0-693a18d388ca_01a20d0f-7cae-7722-825b-57295984723b.jsonl",
    "tables":S/"12/01/rollout-2026-12-01T01-21-32-01a22d79-e26d-7580-a997-f94e84408806.jsonl",
    "remote":S/"12/01/rollout-2026-12-01T01-21-21-01a22d79-b7d3-7bc0-b1cf-bce7a7c7151a.jsonl",
    "matrix":S/"12/01/rollout-2026-12-01T01-21-26-01a22d79-cc29-75a1-ba68-f33dba416cfc.jsonl",
}
def events(path):
    with path.open('rb') as f:
        for n,raw in enumerate(f,1):
            t=json.loads(raw)
            yield n,t.get('timestamp',''),t.get('type'),t.get('payload',{})

def root_bounds():
    matches=[]
    with SOURCES["hq"].open("rb") as f:
        for n,raw in enumerate(f,1):
            item=json.loads(raw);p=item.get('payload',{})
            if p.get('role')=='user' and 'SUPPLEMENT_CL849_S13_TARGET_PACKAGE.md' in str(p.get('content')) and '84b96f681f4ae0021f5fa2912280382f9440b3c63108b21c63a8b5a0f2ba263f' in str(p.get('content')):
                matches.append(item['timestamp'])
    if not matches:raise ValueError('S13 user routing record unavailable')
    return matches[-1]
    
def operations(name,args):
    out=[]
    if name not in ('exec','functions.exec'):
        return [name]
    for op in ('apply_patch','exec_command','write_stdin','mcp__codex_app__update_running_summary','clock__curr_time'):
        if re.search(r'\btools\.'+op+r'\s*\(',args):
            out.append(op)
    return out or ['local JS or tool discovery']

def literal_commands(code):
    # Source-generation text is not a shell command. Preserve raw arguments separately for dynamic expressions.
    pattern=r"""\b(?:cmd|["']cmd["'])\s*:\s*(`(?:\\.|[^`\\])*`|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')"""
    result=[]
    for m in re.finditer(pattern,code,re.S):
        s=m[1]
        if s[0]=='"':
            try:s=json.loads(s)
            except ValueError:s=s[1:-1]
        else:s=s[1:-1].replace('\\n','\n')
        result.append(s)
    return result

def summarize(line):
    # Limit shell transport detection to an actual command position; never grep all raw script bodies.
    cmd=re.sub(r"(?ms)@(['\"]).*?^\s*\1@", "[here-string]", line)
    remote=bool(re.search(r"(?im)(?:^|[;&|]\s*|\n)\s*&?\s*(?:[^\s;|]*[\\/])?(ssh|scp|sftp)(?:\.exe)?(?:\s|$)",cmd))
    indirect=re.findall(r"(?im)(?:^|[;&|]\s*|\n)\s*&?\s*(?:python(?:3|\.exe)?|py)\s+[^\n;|]{1,300}",cmd)
    return dict(shell=cmd,direct_transport=remote,interpreter_entries=indirect)

def scan(dest):
    s11=root_bounds()
    dest.mkdir()
    overview={}
    index=[]
    for name,path in SOURCES.items():
        rows={}
        end=0
        for n,t,typ,p in events(path):
            end=n
            if t<s11 or typ!='response_item':continue
            tag=p.get('type')
            ident=p.get('call_id')
            if tag in ('function_call','custom_tool_call'):
                args=p.get('arguments',p.get('input',''))
                if not isinstance(args,str):args=json.dumps(args,ensure_ascii=False)
                ops=operations(p['name'],args)
                cmds=[summarize(c) for c in literal_commands(args)] if 'exec_command' in ops else []
                rows[ident]=dict(line=n,phase='S13',utc=t,tool=p['name'],ops=ops,commands=cmds,args=args)
            if tag in ('function_call_output','custom_tool_call_output') and ident in rows:
                body=p.get('output','')
                if not isinstance(body,str):body=json.dumps(body,ensure_ascii=False)
                rows[ident].update(output_line=n,output_sha=hashlib.sha256(body.encode()).hexdigest(),
                                   rc_values=re.findall(r'["\\]*exit_code["\\]*\s*:\s*(-?\d+)',body),
                                   diagnostic_lines=[x[:600] for x in body.splitlines() if re.search(
                                       r'Cannot find path|not found|No such file|Traceback|ParameterBinding|not recognized|ParserError|KeyError|AssertionError|ValueError|PermissionDenied',x,re.I)][:5])
        with (dest/(name+'.json')).open('x',encoding='utf-8') as f:
            json.dump(dict(source=str(path),start_utc=s11,tail_line=end,tool_calls=rows),f,indent=2,ensure_ascii=False)
        with path.open('rb') as source,(dest/(name+'_raw.jsonl')).open('xb') as rawout:
            for n,raw in enumerate(source,1):
                item=json.loads(raw)
                if n<=end and item.get('timestamp','')>=s11 and item.get('type')=='response_item' and item.get('payload',{}).get('type') in ('function_call','custom_tool_call','function_call_output','custom_tool_call_output'):
                    rawout.write(raw)
        overview[name]={'calls':len(rows),'tail_line':end,'direct_transport_shell_calls':[r['line'] for r in rows.values()
                       if any(c['direct_transport'] for c in r['commands'])]}
        for r in rows.values():
            if 'exec_command' in r['ops']:
                cmds=' || '.join(c['shell'].replace('\n',' ') for c in r['commands'])
                if not cmds:cmds='DYNAMIC: '+r['args'].replace('\n',' ')
                index.append(f"{name}:{r['phase']}:{r['line']} rc={r.get('rc_values')} {cmds[:520]}")
    (dest/'shell_index.txt').write_text('\n'.join(index)+'\n',encoding='utf-8')
    (dest/'coverage.json').write_text(json.dumps(overview,indent=2),encoding='utf-8')
    print(json.dumps(overview))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('snapshot')
    args=parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_-]+",args.snapshot):
        raise ValueError("simple snapshot label required")
    scan(HERE/args.snapshot)
