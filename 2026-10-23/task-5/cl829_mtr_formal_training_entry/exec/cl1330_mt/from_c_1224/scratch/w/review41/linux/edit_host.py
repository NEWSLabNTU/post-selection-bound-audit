from pathlib import Path
H = Path(__file__).resolve().parent
p = H / 'host_check41.py'
t = p.read_text('utf-8')
t = t.replace("folder = s.fresh(top.resolve().parent, top.name)\n", """import resource
check('no limit of processor time, file size, memory', [resource.getrlimit(getattr(resource, 'RLIMIT_' + k))[0] == resource.RLIM_INFINITY for k in ('CPU', 'FSIZE', 'AS', 'DATA')], [True] * 4)
folder = s.fresh(top.resolve().parent, top.name)
""", 1)
t = t.replace("core_pattern %s' % (", "BLAS %s, core_pattern %s' % (").replace("c.free_gb(folder), Path(", "c.free_gb(folder), numpy.show_config(mode='dicts')['Build Dependencies']['blas']['name'], Path(")
assert t.count('BLAS %s') == 1 and t.count('show_config') == 1 and 'RLIM_INFINITY' in t
p.write_text(t, 'utf-8', newline='\n')
p = H / 'try_host_check.py'
t = p.read_text('utf-8')
t = t.replace("q = HERE / 'host_check41_windows.py'", "t = re.sub(r\"(?m)^check\\('no limit.*$\", '', t)\nq = HERE / 'host_check41_windows.py'")
p.write_text(t, 'utf-8', newline='\n')
