# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"19":["cl1329_keyan11\\b2_1226\\b2_item4b_01.py","b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"],"20":["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl298_core.py","9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"],"25":["cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\s12\\records\\cl885_candidate_and_A\\candidate\\dev35\\cl298\\cl298_core.py","a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6"],"1847":["cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\s12\\records\\cl885_candidate_and_A\\candidate\\dev35\\cl298\\cl243_core.py","5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8"],"1848":["cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\s12\\records\\cl885_candidate_and_A\\candidate\\dev35\\cl298\\cl259_core.py","1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68"],"1850":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1330_dense\\join30\\tree\\cl436_womd_reader_implementation\\s12\\records\\cl885_candidate_and_A\\candidate\\dev35\\cl298\\cl243_core.py","5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8"],"1851":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1330_dense\\join30\\tree\\cl436_womd_reader_implementation\\s12\\records\\cl885_candidate_and_A\\candidate\\dev35\\cl298\\cl259_core.py","1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68"],"1852":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1330_dense\\join30\\tree\\cl436_womd_reader_implementation\\s12\\records\\cl885_candidate_and_A\\candidate\\dev35\\cl298\\cl298_core.py","86a21dc86c56e60a3065a674b97ef1758e834a86cc1b1b23cbd851f6accc9707"]}
buf={}
for i,(f,h) in pins.items():
    b=Path(f).read_bytes()
    check(i,sha(b),h)
    buf[int(i)]=b
def lines(k):
    return buf[k].decode('utf-8-sig').strip().splitlines()
def rc(k):
    s=lines(k+1)
    check('receipt:'+str(k),s[1].split()[-1],pins[str(k)][1])
    check('result:'+str(k),s[-2:],['flags: 0','RESULT: PASS'])
def mark(i,l,term):
    check(str(i)+':'+str(l)+' '+term,term in buf[i].decode('utf-8-sig').splitlines()[l-1],True)
for i,j in [(1847,118),(1850,118),(1848,119),(1851,119)]:
    mark(19,j,pins[str(i)][1])
for i,j in [(25,442),(1852,443),(20,442)]:
    mark(i,j,"return SimpleNamespace(")
    mark(i,j+1,"s_choice=jS, donor_choice=jD, checks=chk")
    if i==20:
        mark(i,j+2,"calibration=Etil, n6_fixed=c6_out)")
    else:
        mark(i,j+1,"checks=chk)")
        mark(i,j-4,"c6_out=c6_out")
for i in (1848,1851):
    mark(i,243,"def first_donor(tier, day, v0, window_ids, repl)")
    mark(i,254,"int(r_idx[pools[j][0]])")
mark(19,126,"SPEED_CELLS = ('NDPNet', 'DenseTNT', 'AutoBot')")
mark(19,1134,'donor_needs_the_deployed_window_table_day_index_not_rebuilt')
check('after',own(),sys.argv[1])
print('RESULT: PASS')
