from pathlib import Path
p = Path('mutants_r2.py'); t = p.read_text('utf-8')
a = """C, "        bad.append(who + 'another gate than the other records')\\n", "        pass\\n"),"""
b = """C, "    if any(x is not None and x[0]['gate'] != h['gate'] for x in map(got.get, ('F_product', 'F_statistics', 'F_acted'))):\\n        bad.append(who + 'another gate than the other records')\\n    if h['gate']['pass']:\\n        window_list(who, h, ids, bad)\\n    return", "    if h['gate']['pass']:\\n        window_list(who, h, ids, bad)\\n    return"),"""
assert t.count(a) == 1
p.write_text(t.replace(a, b), 'utf-8', newline='\n')
