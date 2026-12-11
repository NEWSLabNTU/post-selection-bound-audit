import pathlib,json,hashlib
out=pathlib.Path('/root/autodl-tmp/column_list_v2')
p=out/'sources/data_size_learning_curve_v1/common.py'
print('COMMON_SOURCE')
for i,l in enumerate(p.read_text().splitlines(),1):print(f'{i:4}: {l}')
p=out/'sources/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py'
print('MAP_AND_EGO_SOURCE')
lines=p.read_text().splitlines()
for start,end in [(59,116),(190,218),(337,372)]:
 for i in range(start-1,end):print(f'{i+1:4}: {lines[i]}')
