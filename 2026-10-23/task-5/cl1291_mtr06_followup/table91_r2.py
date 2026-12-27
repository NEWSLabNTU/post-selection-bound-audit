"""PC interim summary, existing administrative tables only. NA means no measurement."""
from pathlib import Path
import csv,hashlib,re,datetime as dt,json
root=Path(__file__).resolve().parent
data={}
for i,(path,sha) in {
  "19":["cl1244_mtr_womd_formal_single_compare\\TABLE_CL1244_SOURCES.tsv","552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4"],
  "2":["cl1284_mtr06_highest_full\\REPORT_CL1284_F_AND_C06.md","207eb330e34a2fb17f557a2ea3a337d1e058f31b1cfb251e7be58f976ca18c33"],
 "7": [
  "cl1282_mtr06_same_device\\SUMMARY_CL1282.tsv",
  "c09b978ef8580599cb3d7752071abceca6f53010e2a915407912070ef6481944"
 ],
 "8": [
  "cl1282_mtr06_same_device\\DECISION_CL1282.json",
  "3839a5596ba9cd6020e8dff60bc2a3c65c56fb939d2e1ebd37c08d11b4d7eb99"
 ],
 "14": [
  "cl1280_environment_evidence\\FLOORS_CL1280.tsv",
  "946fbb7bbfb7f82f17be12875e34ff48ba0dbce3560c88cd4600bf262de15d52"
 ],
 "17": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\9458_10.4.42.241\\stdout.txt",
  "425326c3877026c46ce5bd99081c6ad2e247ce767b3ce58e74fd54752c88c9b7"
 ]
}.items():
    buf=(root.parent/path).read_bytes()
    assert hashlib.sha256(buf).hexdigest()==sha
    data[int(i)]=buf.decode('utf-8-sig').splitlines()
with (root/'TABLE_CL1291_STATUS.tsv').open('x',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['scope','precision_F_vs_C','host','windows','actions','winner_gt1mm','ordered6_gt1mm','all64_gt1mm','winner_changed','ordered_changed','set_changed','A_mm','W_mm','evidence'])
    for j,z in enumerate(csv.DictReader(data[7],delimiter='\t'),2):
        if z['pair'] not in ('MC','HC'): continue
        fields=['actions','winner_above_1mm','ordered_above_1mm','all64_above_1mm','winner_changes','order_changes','set_changes','A_mm','W_mm']
        w.writerow(['CL1282',{'MC':'medium','HC':'highest'}[z['pair']],'241',32,*[z[k] for k in fields],f'SUMMARY_CL1282.tsv:{j}'])
    count={row['single_host']:int(row['actions']) for row in csv.DictReader(data[19],delimiter='\t') if row['seed']=='06'}
    for j,n in [(19,count['133']),(20,count['241']),(21,sum(count.values()))]:
        cols=data[14][j-1].split('\t')
        assert cols[1]=='06'
        a,b,c,d=re.search(r'(\d+) windows; top/order/set (\d+)/(\d+)/(\d+)',cols[6]).groups()
        w.writerow(['archive','medium',cols[2],a,n,*['NA']*3,b,c,d,cols[3],cols[4],f'FLOORS_CL1280.tsv:{j}'])
    w.writerow(['pending','highest','241','5858 target','3150786 target',*['pending']*8,'CL1286 verification pending'])
s=next(t for t in data[17] if t.startswith('LEDGER_PROGRESS ')).split()
start=dt.datetime.fromisoformat('2026-'+re.search(r'(12/15 [0-9:]+) ',data[2][9])[1].replace('/','-')+'+08:00')
end=dt.datetime.fromisoformat(s[-1]).astimezone(start.tzinfo)
rate=int(s[3])/(end-start).total_seconds()
print(s[2:5],rate,(end+dt.timedelta(seconds=(int(s[4])-int(s[3]))/rate)).isoformat())
print([z.strip() for z in data[8] if 'highest1' in z])
