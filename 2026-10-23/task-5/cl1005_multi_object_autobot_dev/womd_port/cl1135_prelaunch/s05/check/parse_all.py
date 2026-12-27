import ast, glob
for f in sorted(glob.glob('stage/*.py') + glob.glob('check/*.py') + glob.glob('src/*.py')):
    ast.parse(open(f, encoding='utf-8').read())
print('python files parse')
