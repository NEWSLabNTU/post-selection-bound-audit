"""Observation only: with fix2, which other link paths still make a system call name a target outside the verified base.
Local fixture; nothing connects anywhere."""
import os
import subprocess
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/d/Codex/2026-10-23/task-5/cl92_server_env_read/tests_fix2')
import test_server_env_read as t

fx = t.Fixture()
try:
    outside = fx.base + '/outside'
    t.write(outside + '/a.dist-info/METADATA', b'Name: dlink\nVersion: OUTSIDE\n')
    t.write(outside + '/METADATA', b'Name: mlink\nVersion: OUTSIDE\n')
    t.write(outside + '/x.pth', b'# OUTSIDE\n')
    t.write(outside + '/site.py', b'# OUTSIDE\n')
    t.write(outside + '/source.py', b'# OUTSIDE\n')
    os.symlink(outside + '/a.dist-info', fx.purelib + '/dlink-1.0.dist-info')
    os.makedirs(fx.purelib + '/mlink-1.0.dist-info')
    os.symlink(outside + '/METADATA', fx.purelib + '/mlink-1.0.dist-info/METADATA')
    os.symlink(outside + '/x.pth', fx.purelib + '/linked.pth')
    os.symlink(outside + '/site.py', fx.purelib + '/site_link.py')
    os.symlink(outside + '/source.py', fx.source_root + '/source_link.py')
    plan = dict(fx.plan, packages=['dlink', 'mlink'], site_files=['site_link.py'], site_text_files=[],
                source_files=[fx.source_root + '/source_link.py'])
    trace = fx.base + '/trace.txt'
    done = subprocess.run(['strace', '-f', '-qq', '-s', '4096', '-e', 'trace=%file', '-o', trace, fx.env + '/bin/python', '-B', '-I', '-'],
                          input=t.runner.build_payload(plan, False), stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=fx.base,
                          env={'PATH': os.environ.get('PATH', '/usr/bin:/bin')}, timeout=240)
    print('exit', done.returncode)
    for line in open(trace, encoding='utf-8', errors='replace'):
        if outside in line:
            print(line.split(None, 1)[1].rstrip().replace(fx.base, '<fx>'))
    print('--- rows')
    for row in (__import__('json').loads(x) for x in done.stdout.decode('ascii').splitlines()):
        if row['kind'] in ('package', 'startup_file', 'site_file', 'source_file'):
            print(row['kind'], row['status'], str(row.get('refused') or [c.get('refused') for c in row.get('candidates', [])]), 'OUTSIDE' in str(row))
finally:
    fx.cleanup()
