import sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).parent))
import make39c as M
s = 'run_refuse39.py'
line = "ends = lambda f: json.loads((f / 'F_endpoint').read_bytes().partition(b'\\n')[0])['document']\n"
M.sub(s, line, '')
M.sub(s, 'P = lambda x, s=s7: ', line + 'P = lambda x, s=s7: ')
for name, t in M.T.items():
    (M.F / name).write_text(t, 'utf-8', newline='\n')
print('written', len(M.T))
