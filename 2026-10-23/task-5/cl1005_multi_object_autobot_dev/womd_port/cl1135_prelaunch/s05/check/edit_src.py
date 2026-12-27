"""Two edits before the first run: the tmux server is no process of the start; texts and two more cases in t_evidence.sh."""
def sub(p, *pairs):
    t = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert t.count(a) == 1, (p, a, t.count(a))
        t = t.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='\n').write(t)


sub('src/wmo_evidence.py', ("""                with open('/proc/%s/cmdline' % n, 'rb') as f:
                    c = f.read().decode('utf-8', 'replace')
""", """                with open('/proc/%s/comm' % n) as f:
                    if f.read().startswith('tmux: server'):      # keeps the words of the call that first opened it, runs nothing of it
                        continue
                with open('/proc/%s/cmdline' % n, 'rb') as f:
                    c = f.read().decode('utf-8', 'replace')
"""))
sub('src/t_evidence.sh', ('5 "PID: the label process, not a shell"', '5 "PID: the label process of this call, not a shell"'))
with open('src/t_evidence.sh', 'a', encoding='utf-8', newline='\n') as f:
    f.write('copy run_record_lost RUN.json; judge run_record_lost 5 "RUN.json: which run this is"\n'
            'copy exit_report_lost POST_EXIT.json; judge exit_report_lost 5 "POST_EXIT.json"\n')
