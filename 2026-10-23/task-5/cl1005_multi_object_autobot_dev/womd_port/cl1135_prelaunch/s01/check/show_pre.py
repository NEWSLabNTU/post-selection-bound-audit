import json
b = json.load(open('fetched/pre_positive/PREFLIGHT_B.json', encoding='utf-8'))
for k, v in b['modules'].items():
    print(k, '| loaded before the call:', v['loaded_before_the_call'], '|', v['file_after'])
print(b['REPLACED'])
for c in ('positive', 'neg_load', 'neg_mask', 'neg_guard'):
    j = json.load(open('fetched/pre_%s/PREFLIGHT_B.json' % c, encoding='utf-8'))
    print(c, json.dumps(j['checks'], ensure_ascii=False)[:2500])
s = json.load(open('fetched/SELECTED.json', encoding='utf-8'))
print(s['excluded'], s['scenes_examined'], s['same_arguments'])
