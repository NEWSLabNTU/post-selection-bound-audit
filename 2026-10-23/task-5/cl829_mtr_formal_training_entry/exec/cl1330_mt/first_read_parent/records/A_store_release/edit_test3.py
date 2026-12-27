from pathlib import Path
p = Path(__file__).with_name('test_release.py')
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
sub("""    x = json.loads(Path(sys.argv[2]).read_bytes())
    p, h = issue41.issue(Path(x['inputs']['npz_root']).parent / 'issue', Q / 'code', x)
""", """    x = json.loads(Path(sys.argv[2]).read_bytes())['parts']
    p, h = issue41.issue(T / 'with_makeup', Q / 'code', x)
""")
sub("""code_root=(Q / 'code').resolve())), 'accepted')
end()""", """code_root=(Q / 'code').resolve())), 'accepted')
    q = [subprocess.run([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(p), x, 'check'], capture_output=True, timeout=110) for x in (h, other)]
    said = [json.loads(x.stdout.splitlines()[-1]) for x in q]
    check('the same through parent41.py check, with its digest and with another', [(x.returncode, y['state'], y.get('category')) for x, y in zip(q, said)], [(0, 'accepted', None), (10, 'refused', 'digest')])
end()""")
p.write_text(t, 'utf-8', newline='\n')
print('done')
