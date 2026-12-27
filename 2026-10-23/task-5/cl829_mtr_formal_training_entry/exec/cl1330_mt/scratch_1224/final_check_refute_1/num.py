import json, re
from hashlib import sha256
from pathlib import Path
E=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt'); O=E/'first_read_final/dress/receipts_4'
J=lambda n: json.loads((O/n).read_bytes())
for s in ('07','08'):
    a={k:J('ACCEPTED_%s_%s.json'%(s,k))['bytes']/1e9 for k in ('F','C','O','O_CERT')}
    p=J('PRELABEL_202610%s.json'%s); four=sum(a.values()); st=p['bytes']/1e9-four
    print(s,{k:round(v,2) for k,v in a.items()},'four',round(four,2),'pass',round(p['bytes']/1e9,2),'stage+inputs',round(st,2),'files/window',round(p['files']/5858,3),'left after four+one more F',round(st-four-a['F'],2),'left after four only',round(st-four,2))
d=E/'first_read_parent/DELIVERY_FIRST_READ_PARENT_MTR_20261223.md'
r=(E/'first_read_parent/CLAIMS_DELIVERY_FIRST_READ_PARENT_MTR_20261223.txt').read_text('utf-8')
h=sha256(d.read_bytes()).hexdigest(); print('receipt names digest of file as it stands:', 'draft sha256 after fill: '+h in r, 'open places in it', '{{' in d.read_text('utf-8'))
print(re.findall(r'^写于.*$', d.read_text('utf-8'), re.M)[:1])
def lines(p, w):
    return [(i,l[:150]) for i,l in enumerate((E/'first_read_final'/p).read_text('utf-8').splitlines(),1) if w in l]
for p,w in (('records/final_numbers/dress_numbers.txt','all three side by side'),('records/final_numbers/dress_numbers.txt','fits and features below a hundredth, compared here: True'),('records/final_numbers/dress_numbers.txt','prelabel rc 0'),('records/final_numbers/dress_numbers.txt','peak 5541 MB'),('records/final_numbers/time_numbers.txt','EXTRAPOLATED at 94 MB/s'),('records/final_numbers/time_numbers.txt','S5 ran or ready 84.4 %'),('records/final_numbers/time_numbers.txt','at 3 MB/s: 3.86 h'),('records/site241/b07_b08_look1.txt','same rc 0 | files=38 failed=0')):
    print(p.split('/')[-1],'|',w,'->',lines(p,w))
