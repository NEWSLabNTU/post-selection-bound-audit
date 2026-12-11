"""Evidence for fix4, local fixture only, nothing connects anywhere.  Keeps two whole-process raw straces (with -S, and without it as the
control) over the same harmless startup traps, marks where startup ends, and compares sys.path and purelib with and without -S."""
import json
import os
import re
import subprocess
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/d/Codex/2026-10-23/task-5/cl92_server_env_read/tests_fix4')
import test_server_env_read as t

OUT = '/mnt/d/Codex/2026-10-23/task-5/cl92_server_env_read/fixture_evidence_fix4'
ENV = {'PATH': os.environ.get('PATH', '/usr/bin:/bin')}


def traps(fx):
    marks = {}
    outside = fx.base + '/outside'
    for name in ('trap.pth', 'sitecustomize.py', 'usercustomize.py'):
        marks[name] = fx.base + '/ran-' + name
        t.write(fx.purelib + '/' + name, ('import os; open(%r, "w").close()\n' % marks[name]).encode())
    marks['linked.pth'] = fx.base + '/ran-linked.pth'
    t.write(outside + '/x.pth', ('import os; open(%r, "w").close()\n' % marks['linked.pth']).encode())
    os.symlink(outside + '/x.pth', fx.purelib + '/linked.pth')
    return marks, dict(fx.plan, packages=['numpy'], site_files=[], site_text_files=[])


def run_case(label, flags, summary):
    fx = t.Fixture()
    try:
        marks, plan = traps(fx)
        raw = '%s/raw_trace_%s.txt' % (OUT, label)
        done = subprocess.run(['strace', '-f', '-qq', '-s', '4096', '-o', raw, fx.env + '/bin/python'] + flags, input=t.runner.build_payload(plan, False),
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=fx.base, env=ENV, timeout=240)
        lines = open(raw, encoding='utf-8', errors='replace').read().splitlines()
        first = [i for i, line in enumerate(lines) if re.match(r'\d+\s+read\(0, ', line)][0]
        rows = [json.loads(x) for x in done.stdout.decode('ascii').splitlines()]
        env = t.one(rows, 'env')

        def named(part):
            return [re.sub(r'^\d+\s+', '', line).replace(fx.base, '<fx>')[:150] for line in part
                    if not re.match(r'\d+\s+read\(', line) and (fx.purelib in line or fx.base + '/outside' in line)]
        summary.append('=== %s  flags=%s' % (label, ' '.join(flags)))
        summary.append('fixture base (the <fx> below): %s' % fx.base)
        summary.append('exit %d; raw trace %s has %d lines; startup ends at line %d (first read(0, of the script), counted from 1 as %d)' % (done.returncode, os.path.basename(raw), len(lines), first, first + 1))
        summary.append('sentinels that ran: %s' % sorted(name for name, path in marks.items() if os.path.exists(path)))
        summary.append('no_site=%s' % env['flags']['no_site'])
        summary.append('startup phase, calls naming purelib or outside (%d):' % len(named(lines[:first])))
        summary.extend('  ' + line for line in named(lines[:first]))
        summary.append('script phase, calls naming purelib or outside (%d):' % len(named(lines[first:])))
        summary.extend('  ' + line for line in named(lines[first:]))
    finally:
        fx.cleanup()


def layout_compare(summary):
    for label, make_venv in (('conda-style layout (no pyvenv.cfg)', False), ('venv-style layout (with pyvenv.cfg; not what the server path suggests)', True)):
        fx = t.Fixture()
        try:
            if make_venv:
                t.write(fx.env + '/pyvenv.cfg', b'home = /usr/bin\ninclude-system-site-packages = false\n')
            summary.append('=== %s' % label)
            for flags in (['-B', '-I', '-'], ['-B', '-I', '-S', '-']):
                done = subprocess.run([fx.env + '/bin/python'] + flags, input=t.runner.build_payload(fx.plan, False), stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=fx.base, env=ENV, timeout=240)
                env = t.one([json.loads(x) for x in done.stdout.decode('ascii').splitlines()], 'env')
                summary.append('flags %s' % ' '.join(flags))
                summary.append('  no_site=%s  prefix=%s' % (env['flags']['no_site'], env['prefix'].replace(fx.base, '<fx>')))
                summary.append('  purelib=%s' % env['purelib'].replace(fx.base, '<fx>'))
                summary.append('  purelib_problem=%s' % (env['purelib_problem'] and env['purelib_problem'].get('refused')))
                label_path = 'this -S interpreter path, not the training runtime path' if '-S' in flags else 'without -S, for comparison only'
                summary.append('  sys.path (%s)=%s' % (label_path, [p.replace(fx.base, '<fx>') for p in env['sys_path']]))
        finally:
            fx.cleanup()


summary = []
run_case('with_S', t.FLAGS, summary)
run_case('without_S_control', [f for f in t.FLAGS if f != '-S'], summary)
layout_compare(summary)
open(OUT + '/s_flag_comparison.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(summary) + '\n')
print('\n'.join(summary))
