from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/records/edits/e30_read_again.py'); t=p.read_text('utf-8')
a=t.index("change('rehearsal/labels_try42.py',"); b=t.index("change('rehearsal/run41.py',")
t=t[:a]+'''change('rehearsal/labels_try42.py',
("    def disk(n, word='file_unreadable', kind=Refused, pauses=None):\\n        t = truth(folder / ('run_disk_%s_%s_%s' % (n, word, pauses)), src, entry)\\n",
 "    told = []\\n\\n    def disk(n, word='file_unreadable', kind=Refused, pauses=None, end='.pkl'):\\n        t = truth(folder / ('run_disk_%s_%s_%s%s' % (n, word, pauses, '' if end == '.pkl' else '_notes')), src, entry)\\n"),
("            if path.endswith('.pkl') and scenes[2]['id'] in path and left[0]:\\n", "            if left[0] and (path == end or end == '.pkl' and path.endswith(end) and scenes[2]['id'] in path):\\n"),
("""        return got if isinstance(got, str) else all(np.array_equal(a, b) for a, b in zip(got, y)), t.source.fit['read_again'], left[0]
""", """        x = [json.loads(b) for b in t.r.path('ACCESS', SEED).read_bytes().splitlines()][1:]
        told.append([(b['state'], b['read_again']) for b in x] == [('label files read' if not isinstance(got, str) else 'label files not read to the end', t.source.fit['read_again'])])
        return got if isinstance(got, str) else all(np.array_equal(a, b) for a, b in zip(got, y)), t.source.fit['read_again'], left[0]
"""),
("""        say(got == want, 'a scene file: ' + name, got)
""", """        say(got == want, 'a scene file: ' + name, got)
    got = disk(2, end=entry['annotations']['path'])
    say(got == (True, 2, 0), 'the annotation file, behind all scenes: unreadable twice', got)
    say(told == [True] * 6, 'how often is one line behind each access record, also of a refused source', told)
"""))
'''+t[b:]
p.write_text(t,'utf-8',newline='\n')
