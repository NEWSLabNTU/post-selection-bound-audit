"""Correction note: this session's own record, from its start to the Write of the 22:16 status (the window no rule-12 scan covered).

Reads that one named file only.  Lists, by tool call, with no judgement:
  delete, move, in_place, overwrite-style writes to existing paths, sends that did not go through ssh_log.py, refusals and errors
  (with the tool call that followed), and every call that names the runner.
Records without a timestamp are API copies of the same call and are counted, not listed.

usage: python -I -B scan_history.py"""
import datetime, json, re, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
J = 'C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl'
END = 'STATUS_CL417_2026-11-21_2216_restart_on_evo.md'
TZ = datetime.timezone(datetime.timedelta(hours=8))
RX = [('delete', re.compile(r'\brm\s|\brmdir\b|rmtree|os\.remove|os\.unlink|Remove-Item|\s-delete\b')),
      ('move', re.compile(r'\bmv\s|os\.rename|os\.replace|Move-Item')),
      ('in_place', re.compile(r'\bsed\s+-i')),
      ('direct_transport', re.compile(r'(?<![\w./-])(ssh|scp|rsync)\s+(-|\S+@)|run139\.ps1|run142\.ps1|subprocess\.[a-z_]+\(\s*\[\s*[\'"](ssh|scp)')),
      ('runner', re.compile(r'run_start_241'))]


def at(ts):
    return datetime.datetime.fromisoformat(ts.replace('Z', '+00:00')).astimezone(TZ).strftime('%m-%d %H:%M:%S')


calls, results, copies, seen, bad = [], {}, 0, set(), 0
end = None
with open(J, 'rb') as f:
    for no, raw in enumerate(f.read().decode('utf-8', 'replace').split('\n'), 1):
        try:
            rec = json.loads(raw)
        except ValueError:
            bad += 1
            continue
        content = (rec.get('message') or {}).get('content') if isinstance(rec, dict) else None
        for c in content if isinstance(content, list) else ():
            if not isinstance(c, dict):
                continue
            if c.get('type') == 'tool_result':
                body = c.get('content')
                results[c.get('tool_use_id')] = (no, bool(c.get('is_error')), body if isinstance(body, str) else json.dumps(body, ensure_ascii=False))
            elif c.get('type') == 'tool_use':
                if not rec.get('timestamp'):
                    copies += 1
                    continue
                if c['id'] in seen:
                    continue
                seen.add(c['id'])
                calls.append((no, rec['timestamp'], c['id'], c['name'], c.get('input') or {}))
                if end is None and c['name'] == 'Write' and str((c.get('input') or {}).get('file_path', '')).replace('\\', '/').endswith('/' + END):
                    end = len(calls)
if end is None:
    sys.exit('STOP: window end not found')
calls = calls[:end]
print('window L%d %s .. L%d %s tool_calls=%d untimed_copies_whole_file=%d unparsed_lines=%d' % (calls[0][0], at(calls[0][1]), calls[-1][0], at(calls[-1][1]), len(calls), copies, bad))
for key, rx in RX:
    n = 0
    print('== ' + key)
    for no, ts, cid, name, inp in calls:
        text = inp.get('command', '') if name in ('Bash', 'PowerShell') else inp.get('content', '') if name == 'Write' else inp.get('new_string', '') if name == 'Edit' else ''
        if key in ('delete', 'move', 'in_place', 'runner', 'direct_transport') and name not in ('Bash', 'PowerShell'):
            continue
        hit = [ln.strip() for ln in text.split('\n') if rx.search(ln)]
        if hit:
            n += 1
            r = results.get(cid, (0, False, ''))
            print('  L%d %s result=L%d%s | %s' % (no, at(ts), r[0], ' ERROR' if r[1] else '', ' || '.join(h[:190] for h in hit[:3])))
    print('== %s calls=%d' % (key, n))
print('== write tools on existing files')
n = 0
for no, ts, cid, name, inp in calls:
    if name in ('Write', 'Edit', 'NotebookEdit'):
        r = results.get(cid, (0, False, ''))
        if r[1] or 'created successfully' in r[2]:
            continue
        n += 1
        print('  L%d %s %s %s' % (no, at(ts), name, str(inp.get('file_path'))[-120:]))
print('== write tools on existing files calls=%d' % n)
print('== refusals and errors')
n = 0
REF = re.compile(r'REFUSED(: denied word|: rm outside[^\n]{0,90}| host)|Permission for this action was denied[^\n]{0,120}|^Permission denied[^\n]{0,90}|\[Errno 13\][^\n]{0,90}|rc=timeout|^STOP:[^\n]{0,120}|Blocked:[^\n]{0,90}', re.M)
for k, (no, ts, cid, name, inp) in enumerate(calls):
    r = results.get(cid, (0, False, ''))
    cmd = str(inp.get('command') or '')
    if 'ALLOWED_RM' in r[2] or 'def main()' in r[2]:
        continue
    m = REF.search(r[2])
    if not m and not r[1]:
        continue
    n += 1
    nx = calls[k + 1] if k + 1 < len(calls) else None
    print('  L%d %s %s%s | %s' % (no, at(ts), name, ' ERROR' if r[1] else '', ' '.join((m.group(0) if m else r[2][:150]).split())[:170]))
    if nx:
        print('     next L%d %s %s | %s' % (nx[0], at(nx[1]), nx[3], ' '.join(str(nx[4].get('description') or nx[4].get('file_path') or nx[4].get('command') or '').split())[:120]))
print('== refusals and errors calls=%d' % n)
print('scan_end')
