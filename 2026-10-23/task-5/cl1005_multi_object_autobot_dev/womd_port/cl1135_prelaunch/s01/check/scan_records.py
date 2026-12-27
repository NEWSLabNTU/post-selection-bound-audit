import json, re, sys
pat = re.compile('unitraj|cl196|miniforge|metadrive|window_candidates|interpreter|python|common_utils|base_dataset', re.I)
def walk(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items(): walk(v, p + '/' + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, p + '[%d]' % i)
    elif pat.search(p) or pat.search(str(o)): print('   ', p[-200:], '=', str(o)[:220])
for f in sys.argv[1:]:
    print('=====', f); c = json.load(open(f, encoding='utf-8')); print(list(c)[:40]); walk(c)
