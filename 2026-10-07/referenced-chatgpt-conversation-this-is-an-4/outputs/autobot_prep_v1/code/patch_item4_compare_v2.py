"""Two harness changes to item4_compare.py after its first run (the field classification table and all tolerances are untouched):
1. the regenerated side now also records h5_dtypes (the production export had it, the regenerated loader did not -> a harness asymmetry);
2. a difference in the ORDER of dictionary keys with an identical key SET is reported as its own status 'ORDER' (criterion c of the task names the key set),
   instead of being merged with a key-set difference. A key-set difference is still a category-c failure."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
rep("return sn, rec, dict(group_name=k, h5_path=v['h5_path'], file_list_entry={kk: (vv if isinstance(vv, str) else np.asarray(vv)) for kk, vv in v.items()})",
    "return sn, rec, dict(group_name=k, h5_path=v['h5_path'], file_list_entry={kk: (vv if isinstance(vv, str) else np.asarray(vv)) for kk, vv in v.items()}, h5_dtypes={n: str(g[n].dtype) for n in g.keys()})")
rep("            if list(la) != list(lb): detail.append(dict(sample=s['key'], pattern=root, path=root, category='c', status='FAIL:key set / order differs', max_abs='', max_ulp='', prod_value='', regen_value='')); st['key_sets_equal_' + root[:-1]] = False; common = [k for k in la if k in lb]\n            else: st['key_sets_equal_' + root[:-1]] = True; common = list(la)\n",
    "            st['key_sets_equal_' + root[:-1]] = set(la) == set(lb); st['key_order_equal_' + root[:-1]] = list(la) == list(lb); common = [k for k in la if k in lb]\n"
    "            if set(la) != set(lb): detail.append(dict(sample=s['key'], pattern=root, path=root, category='c', status='FAIL:key set differs', max_abs='', max_ulp='', prod_value=str([k for k in la if k not in lb][:5]), regen_value=str([k for k in lb if k not in la][:5])))\n"
    "            elif list(la) != list(lb): detail.append(dict(sample=s['key'], pattern=root, path=root, category='order', status='ORDER:same key set, different key order', max_abs='', max_ulp='', prod_value='', regen_value=''))\n")
rep("    verdict = '未通过' if (fails or abnormal or not all(x['top14_identical'] for x in sample_res)) else ('逐位相同' if not nonid else '数值等价')\n",
    "    verdict = '未通过' if (fails or abnormal or not all(x['top14_identical'] for x in sample_res)) else ('逐位相同' if not nonid else '数值等价')\n    order_only = [d['sample'] + ' ' + d['path'] for d in detail if d['status'].startswith('ORDER')]\n")
rep("machine_fields_recorded=sum(d['category'] == 'f' for d in detail), verdict_on_verified_samples=verdict,",
    "machine_fields_recorded=sum(d['category'] == 'f' for d in detail), verdict_on_verified_samples=verdict, key_order_differs_with_same_key_set=order_only, harness_version='v2 (see patch_item4_compare_v2.py)',")
open(p, 'w', encoding='utf-8', newline='\n').write(s); print('patched')
