from common_t import *
O = out_dir('t5')
r = cut(O, 'plain_03', 'S', drop_seeds('20261007', '20261008') + ('EXIT_20261006', 'HANDED_', 'CHECK_', 'STATE_'))
q = r / 'admin/STORE_20261006.jsonl'
q.write_bytes(q.read_bytes().split(b'\n')[0] + b'\n')
print('S 06 died before F_product, 4 GB free, nobody is at work')
look(r, set(), free=4e9)
