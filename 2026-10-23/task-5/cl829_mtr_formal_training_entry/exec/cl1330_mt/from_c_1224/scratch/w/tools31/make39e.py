import sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).parent))
import make39c as M
M.sub('make_shapes39.py', "for k in K.RAW}\n", "for k in K.RAW}\nout.add('F_statistics\\ttable/*/support\\ttext 至少150窗口')          # items18_k31.py, once a cell holds 150 windows\n")
M.sub('check_records39.py', "    if passed and abs(c['E_FDE']", "    if passed and native and abs(c['E_FDE']")
s = 'run_refuse39.py'
line = "ends = lambda f: json.loads((f / 'F_endpoint').read_bytes().partition(b'\\n')[0])['document']\n"
M.sub(s, line, '')
M.sub(s, 'P = lambda x, s=s7: ', line + 'P = lambda x, s=s7: ')
if __name__ == '__main__':
    for name, t in M.T.items():
        (M.F / name).write_text(t, 'utf-8', newline='\n')
    print('written', len(M.T))
