p = 'src/q2_identity.py'
s = open(p, encoding='utf-8').read()
a = "py = ours['child'].get('python') or os.path.realpath(sys.executable)\n"
b = """env_sh = '/home/thsxw/cl131/cl1005_multiobj/womd/v4/env.sh'                  # the formal caller loads it and then says "python"
first = [x for x in open(env_sh, encoding='utf-8').read().split() if x.startswith('PATH=')][0][5:].split(':')[0]
py = os.path.join(first, 'python')
"""
assert s.count(a) == 1
open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(a, b))
import ast
ast.parse(open(p, encoding='utf-8').read())
print('ok')
