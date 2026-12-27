def rep(p, R):
    s = open(p, encoding='utf-8').read()
    for o, n in R:
        assert s.count(o) == 1, (p, o)
        s = s.replace(o, n)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)


rep('code/launch/ho_access_log.py', [
    ("  ho_access_log.py end   READER.py LOG START_LINE_SHA256 RECORD POST_EXIT.json FINAL.json         after the label process has ended\n",
     "  ho_access_log.py end   READER.py LOG START_LINE_SHA256 RECORD POST_EXIT.json FINAL.json         after the label process has ended\n"
     "  ho_access_log.py end   READER.py LOG START_LINE_SHA256 RECORD --not-started NOT_STARTED.json    no label process was started, shown by the server-side report:\n"
     "                                                                                                 written as 0 windows, exit 3\n"),
    ("        p, f = json.load(open(post, encoding='utf-8')), json.load(open(final, encoding='utf-8'))\n"
     "        if p['run']", "        f = json.load(open(final, encoding='utf-8'))\n"
     "        if post == '--not-started':\n"
     "            if f['report'] != 'not_started' or f['label_openings'] != 0 or not all(f['items'].values()) or f['run']['shared_log_start_line_sha256'] != start_sha:\n"
     "                no('the report does not show that this start never happened')\n"
     "            f = {'windows_read': 0, 'exit_code': 3, 'time': datetime.fromisoformat(f['written']).strftime('%Y-%m-%dT%H:%M:%S%z')}\n"
     "            p = None\n"
     "        else:\n"
     "            p = json.load(open(post, encoding='utf-8'))\n"
     "        if p and (p['run']"),
    ("or p['4_exit']['raw'] != f['exit_code']:", "or p['4_exit']['raw'] != f['exit_code']):")])
rep('check/try_log.py', [("new = open(log, 'rb').read()\n", """new = open(log, 'rb').read()
log = d + '/log2.md'
shutil.copyfile(real, log)
run('start of a run that never starts', 0, *S('s2', 'm2'))
sha = H(open(d + '/m2', 'rb').read().rstrip(b'\\n'))
for nm, o, want in (('report not shown', '未知', 3), ('report shown', 0, 0)):
    json.dump({'report': 'not_started', 'label_openings': o, 'items': {'x': True}, 'written': '2026-12-14T15:00:00+08:00', 'run': {'shared_log_start_line_sha256': sha}}, open(d + '/NS.json', 'w'))
    run('end without a start, ' + nm, want, 'end', reader, log, sha, d + '/n%s' % want, '--not-started', d + '/NS.json')
print(open(log, encoding='utf-8').read().splitlines()[-1])
""")])
