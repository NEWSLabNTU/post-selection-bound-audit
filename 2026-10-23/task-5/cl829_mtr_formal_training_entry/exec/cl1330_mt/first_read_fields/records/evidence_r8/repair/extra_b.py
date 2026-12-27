"""check_extra38 when something of C is lost between the sealed journal and the joint step, or in paired(). Uses extra_a's joint step."""
import re
src = open('extra_a.py', encoding='utf-8').read().split("case('unchanged')")[0].replace('extra_a_', 'extra_b_')
exec(src)
def bad_file(target, arm):                                # a copy of the seed folder with one byte of one record changed
    import shutil
    f = out / ('copy_%s_%s' % (target.name, arm)); f.mkdir()
    for p in target.iterdir():
        if p.is_file(): shutil.copy(p, f / p.name)
    b = bytearray((f / arm).read_bytes()); b[-3] ^= 1; (f / arm).write_bytes(bytes(b)); return f
f = bad_file(good[0], 'C_product'); case('C_product of 06 damaged', folders=[f] + good[1:])
print('   C status:', J(out / 'C_product of 06 damaged' / N['certificate'])['seeds'])
s = J(out / 'C_product of 06 damaged' / N['statistics'])['beside_the_tables']; print('   certificate_received', s['certificate_received'], 'failed', s['certificate_failed'], 'tables', sorted(s['certificate_pairs']))
import shutil
g = out / 'copy_no_C_product'; shutil.copytree(good[0], g); (g / 'C_product').unlink()
x = J(g / 'receipts.json'); x['handed']['receipts'].pop('C_product'); x['handed']['unrecorded'] = {'C_product': 'OSError', 'C_product_2': 'OSError'}; (g / 'receipts.json').write_text(json.dumps(x))
case('C_product of 06 never written', folders=[g] + good[1:])
def cb(*a): raise ValueError('made-up')
a, b = swap(staged, 'compare', cb); case('C against F fails for every seed', during=a, after=b)
s = J(out / 'C against F fails for every seed' / N['statistics'])['beside_the_tables']; print('   certificate_received', s['certificate_received'], 'failed', s['certificate_failed'], 'tables', sorted(s['certificate_pairs']))
