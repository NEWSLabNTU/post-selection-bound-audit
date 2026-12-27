from pathlib import Path
p = Path(__file__).parent / 'make39k.py'
t = p.read_text('utf-8')
a = "if __name__ == '__main__':\n"
assert t.count(a) == 1
t = t.replace(a, '''s = 'run_missing39.py'
M.sub(s, "<folder with the seed folders> <absent|changed>", "<folder with the seed folders> <absent|changed> <folder of the original programs' own route>")
M.sub(s, "ref = runs / 'refA/aggregate'\\n", "ref = Path(sys.argv[4]) / 'aggregate'\\n")
s = 'drive39.py'
for how in ('absent', 'changed'):
    M.sub(s, "*D('missing_%s', '.'), '%s']" % (how, how), "*D('missing_%s', '.'), '%s', str(before / 'refA')]" % (how, how))
''' + a)
p.write_text(t, 'utf-8')
