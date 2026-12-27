p='code/v1/ho_label.py'; s=open(p,encoding='utf-8').read()
o="    W, C = m.W, m.C\n    binding = m.READER.REAL\n"
assert s.count(o)==1
s=s.replace(o,o.replace("    binding","    if R.test.get('donor_stream'):\n        W.DONOR_STREAM = tuple(R.test['donor_stream'])\n    binding"))
open(p,'w',encoding='utf-8',newline='\n').write(s)
