A=readtsv(identify('XW19'))
B=readtsv(identify('XM15'))
p=doc('XM20')[1:]
assert sha(identify('XM20'))=='1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4'
assert len(A)==len(B)==len(set(p))==len(p)==100
assert all(sha(T/x['T5_relative'])==x['sha256'] for x in readtsv(identify('XM05')))
table=[('root_id','identity_candidate_241','expected_identity_sha256','converted','reference_rows','artifact_mtr','use')]
for w,b,s in zip(A,B,p):
 rid='training-'+s
 assert re.fullmatch('[0-9]{5}',s) and rid==w['root_id']==b['root_id']
 assert b['identity_original_sha_only']==w['identity_original_sha256']
 assert w['h_count']==b['reference_rows'] and '/'+s+'/' in b['train_mtr_241']
 table.append((rid,'/mnt/evo/thsxw/womd_train/converted_v2/'+s+'/raw_identity.jsonl',w['identity_original_sha256'],w['converted'],b['reference_rows'],b['artifact'],'conditional request only. live bytes unverified'))
print(len(table)-1,sum(int(a['converted'])for a in A),sum(int(a['reference_rows'])for a in B))
tab('mtr/IDENTITY241.tsv',table)
