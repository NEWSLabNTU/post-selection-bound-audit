import re, os
R = r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt'
t = open(R + r'\from_c_1224\session\workflows\wf_74d18f85-26c.json', encoding='utf-8').read()
for m in list(re.finditer(r'.{500}twice_01.{500}', t))[:1]: print(m[0])
for m in list(re.finditer(r'.{300}six .{0,60}runs.{400}', t))[:2]: print('---', m[0])
t = open(R + r'\from_c_1224\session\workflows\wf_8b830df0-82f.json', encoding='utf-8').read()
for m in list(re.finditer(r'.{200}rel/site_01.{200}|.{200}site_01.{200}', t))[:1]: print('---', m[0])
t = open(R + r'\from_c_1224\session\workflows\wf_e8b425a8-030.json', encoding='utf-8').read()
for m in list(re.finditer(r'.{200}order_any.{200}', t))[:1]: print('---', m[0])
