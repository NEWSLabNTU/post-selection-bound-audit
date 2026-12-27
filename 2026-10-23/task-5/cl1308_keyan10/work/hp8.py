import ast,zipfile,json,hashlib
fd=identify('ZA88').parent
src=ast.parse(identify('ZA88').read_text('utf8'))
bindings={n.targets[0].id:ast.literal_eval(n.value)for n in src.body if isinstance(n,ast.Assign) and isinstance(n.value,(ast.Constant,ast.List,ast.Set))}
refs=['ZH07','ZH08','ZQ02','ZA95']
h=lambda s:hashlib.sha256(s).hexdigest()
assert bindings['REVIEWS']==[sha(identify(k))for k in refs[:3]]
assert sha(identify('ZH02'))==bindings['GRANT'] and sha(identify('ZH00'))==bindings['REQUEST']
assert sha(fd/'code_only.zip')==bindings['BUNDLE'] and sha(identify('ZA87'))==bindings['MANIFEST']
with zipfile.ZipFile(fd/'code_only.zip') as z:
 m=json.loads(identify('ZA87').read_bytes())
 assert len(m)==51 and len(z.namelist())==52 and set(z.namelist())==set(m)|{'files.json'} and z.read('files.json')==identify('ZA87').read_bytes()
 assert all(h(z.read(k))==v for k,v in m.items()) and m['hp07_fd.py']==bindings['LINK']
rows=readtsv(identify('ZH12'))
assert len(rows)==18 and sum(int(x['members']) for x in rows if x['phase']=='H')==24104
assert all(x['run']==bindings['RUN'] and x['state']=='NOT_SPENT'for x in rows)
a=[('PC preparation only','value or required coverage','source or time of use')]
for k in ['RUN','PY','GRANT','REQUEST','BUNDLE','MANIFEST','TREE','LINK','OBJECTS']:a.append((k,bindings[k],'origin_outer.py:19-30'))
for i,k in enumerate(refs):a.append(('reviews[%d]'%i,sha(identify(k)),str(identify(k).relative_to(T))))
for k in ('ZA88','ZA89','ZH12'):
 a.append((identify(k).name,sha(identify(k)),str(identify(k).relative_to(T))))
for k in sorted(bindings['EVIDENCE']):a.append(('evidence.'+k,'actual original-domain verified receipt hash','required at admission. No value supplied here'))
a.extend([
('placement','241 GPU0 only. HP07-a01. Prefer HP after MTR acceptance and actual release.','No reservation or live competition'),
('authority','cpu_once then gpu0_once. No scoring. No Q6. No private bytes on PC.','ZH00:18-26'),
('H','15 rows, 24104 file members. Three combo tickets matched by CL253. Three additional weight tickets held until all CPU checks pass.','ZH12, ZA89:36-45'),
('domain','original holder binds admission and controlled output pair1303. CL253 reconciles combos. PC matches authenticated readback of pending.pc only.','ZA88:19-23, ZA89:15-46'),
('runtime','host uid boot valid_from_ns valid_until_ns live Python hash. Verify bwrap, protected mount set, readonly exclusion, no writes by other sessions.','ZA88:77-106,166-209. Prior binaries ZA76 only'),
('minimum','strictly above 74832956439 + 10 planned + 3 cpu_h totals in bytes. GPU strictly above model+contexts+workspace+inputs_outputs+reserve.','ZA88:34-39,60-75'),
('limits','each process_headroom >= process_allowance > cpu_h. Disk >= 2147483648. Baseline free memory, ext4 flags and df alone cannot certify effective quota.','Bind fresh quota_basis runtime_basis domain_basis before any ticket'),
('one use','authenticate holders, scope, PC prelog and 18 obligations before use. No activation here. Original outer, live binding and pending.pc matching required.','LOCK on ambiguous or changed state. ACCOUNTED_ONLY is not a score')])
tab('auto/HP_INPUTS.tsv',a)
print(len(a))
