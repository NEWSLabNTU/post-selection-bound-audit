"""One condition written shorter; the unit cases of the gate get a start line and two cases of the mark.  Before the first run."""
def edit(n, pairs):
    t = open('src/' + n, encoding='utf-8').read()
    for a, b in pairs:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    open('src/' + n, 'w', encoding='utf-8', newline='\n').write(t)


edit('wmo_evidence.py', [("        if n in N and text_of(os.path.join(d, n)) != '' or n in N and os.lstat(os.path.join(d, n)).st_size:\n", "        if n in N and os.lstat(os.path.join(d, n)).st_size:\n")])
edit('t_gate.sh', [("  out=$( MODE=standin CONFIG=none CONFIG_SHA=none RUN_DIR=$T/$n/formal\n", "  out=$( MODE=standin CONFIG=none CONFIG_SHA=none RUN_DIR=$T/$n/formal LINE_SHA=l\n"),
                  ("one log_has_a_line 3", "one start_line_closed 3 \"this start line is closed\" 20000 0 'mkdir $LAUNCH; echo x > $LAUNCH/CLOSED_l'\none another_start_line_closed 0 \"gates passed\" 20000 0 'mkdir $LAUNCH; echo x > $LAUNCH/CLOSED_m'\none log_has_a_line 3")])
