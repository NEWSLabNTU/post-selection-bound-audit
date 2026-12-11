"""CL612 section 5 (dispatch: "a scope record of their tool calls"; rule 13): the scope record of every subagent of this task.  For each
agent transcript given, it prints the agent's label (meta.json), the SHA-256 of its prompt, the Windows paths its prompt names, then every
tool call it made: tool, target (file_path / path + pattern / glob / command), and a flag:
  IN       every path in the call is inside a path the prompt names (a named folder as prefix, a named file exactly);
  OUTSIDE  a path in the call is not (listed with the path);
  NOPATH   a Grep or Glob without a path (it searches the agent's working directory), or a shell command with no absolute path;
  RECURSIVE a shell command with a recursive content search (grep -r/-R, rg, Select-String with -Recurse, find ... grep).
Then, per agent, the counts, and every call that is not IN, again in full.  Read-only on the transcripts; prints only.

usage: python -I -B agent_scope_cl612.py TRANSCRIPT.jsonl [TRANSCRIPT.jsonl ...]"""
import hashlib, json, os, re, sys

PATH_RE = re.compile(r'[A-Za-z]:[\\/][^\s`\'"|,;()<>*?]*|/[dc]/Codex/[^\s`\'"|,;()<>*?]*|/mnt/[dc]/Codex/[^\s`\'"|,;()<>*?]*')


def norm(p):
    p = p.strip().rstrip('.:').replace('\\', '/')
    m = re.match(r'^/(?:mnt/)?([dc])/(.*)$', p)
    if m:
        p = '%s:/%s' % (m.group(1), m.group(2))
    return p.lower().rstrip('/')


def paths_in(text):
    return [norm(p) for p in PATH_RE.findall(text or '')]


def inside(p, named):
    return any(p == n or p.startswith(n + '/') for n in named)


def prompt_of(records):
    for rec in records:
        if rec.get('type') == 'user':
            content = rec.get('message', {}).get('content')
            if isinstance(content, str):
                return content
            if isinstance(content, list):
                return '\n'.join(c.get('text', '') for c in content if isinstance(c, dict) and c.get('type') == 'text')
    return ''


def calls_of(records):
    for rec in records:
        if rec.get('type') != 'assistant':
            continue
        for c in rec.get('message', {}).get('content') or []:
            if isinstance(c, dict) and c.get('type') == 'tool_use':
                yield c.get('name'), c.get('input') or {}


RECURSIVE = re.compile(r'grep\s+(-\w*[rR]|--recursive)|\brg\s|Select-String[^|]*-Recurse|Get-ChildItem[^|]*-Recurse[^|]*\|\s*Select-String|find\s[^|]*(-exec\s+grep|\|\s*xargs\s+grep)')
total = {}
for path in sys.argv[1:]:
    raw = open(path, 'rb').read()
    records = [json.loads(l) for l in raw.decode('utf-8').splitlines() if l.strip()]
    meta_path = path[:-len('.jsonl')] + '.meta.json'
    meta = json.load(open(meta_path, encoding='utf-8')) if os.path.exists(meta_path) else {}
    prompt = prompt_of(records)
    named = sorted(set(paths_in(prompt)))
    label = meta.get('description', '?')
    print('AGENT %s | %s | transcript sha256 %s | prompt chars %d sha256 %s' % (
        os.path.basename(path), label, hashlib.sha256(raw).hexdigest(), len(prompt), hashlib.sha256(prompt.encode('utf-8')).hexdigest()))
    for n in named:
        print('  NAMED %s' % n)
    counts, notin = {}, []
    for i, (name, inp) in enumerate(calls_of(records), 1):
        if name in ('Read', 'Write', 'Edit', 'NotebookEdit'):
            target = inp.get('file_path', '')
            ps = paths_in(target) or [norm(target)]
        elif name in ('Grep', 'Glob'):
            target = 'path=%s pattern=%s glob=%s' % (inp.get('path'), inp.get('pattern'), inp.get('glob'))
            ps = paths_in(inp.get('path') or '')
        elif name in ('Bash', 'PowerShell'):
            target = inp.get('command', '')
            ps = paths_in(target)
        else:
            target = json.dumps(inp, ensure_ascii=False)[:300]
            ps = paths_in(target)
        flags = []
        if name in ('Grep', 'Glob') and not inp.get('path'):
            flags.append('NOPATH')
        if name in ('Bash', 'PowerShell') and not ps:
            flags.append('NOPATH')
        if name in ('Bash', 'PowerShell') and RECURSIVE.search(target):
            flags.append('RECURSIVE')
        out = [p for p in ps if not inside(p, named)]
        if out:
            flags.append('OUTSIDE ' + ' '.join(sorted(set(out))))
        flag = '; '.join(flags) if flags else 'IN'
        key = flag.split(' ')[0]
        counts[key] = counts.get(key, 0) + 1
        line = '  CALL %03d %s | %s | %s' % (i, name, target.replace('\n', ' \\n ')[:600], flag)
        print(line)
        if flag != 'IN':
            notin.append(line)
    print('  COUNTS %s' % json.dumps(counts, sort_keys=True))
    for line in notin:
        print('  NOT_IN' + line[6:])
    for k, v in counts.items():
        total[k] = total.get(k, 0) + v
print('SCOPE agents=%d calls %s' % (len(sys.argv) - 1, json.dumps(total, sort_keys=True)))
