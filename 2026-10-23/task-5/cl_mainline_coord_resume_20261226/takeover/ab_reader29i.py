from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "4038": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4200": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_resume_29i.json",
  "1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02"
 ],
 "4302": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/HANDOFF_AB_ACTIONS_29I.md",
  "5e50deaf5285be75112327bbf8a9ee3fedc2cce8b91800efd5c5254f7970f2b8"
 ],
 "4303": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/CLAIMS_HANDOFF_AB_ACTIONS_29I.txt",
  "aedab41bfd75663297f8f947d8a1c5444a381bdcfcd9fa411611787d725a6faf"
 ],
 "4310": [
  "cl_mainline_coord_resume_20261226\\takeover\\NEXT_PRIMARY_29I.md",
  "e4cdc053d492daef8f03737f259643afdd72de0c5ba9da80adb9bf5ce7eeff31"
 ],
 "4311": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_NEXT_PRIMARY_29I.txt",
  "80e85a22fadbc76571a408fe5179f2dde9a1a9a528ba1a9eaeebd7be66d1c2c3"
 ],
 "4334": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next/supply29i.py",
  "ca4ad19714031b96ea14b558bb4e36e03bb0ca9cd6758bb750441bd24c534cdb"
 ],
 "4335": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next/check_supply.py",
  "190b22c9bc14c9f80d2078f945f2c615ef8282faec90e3ed08bb75b8fefdd3df"
 ],
 "4336": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next/records/first_stderr.txt",
  "5a31a91462a4985af579542e0c0e48e369757b5b95365d93591d05411fadb082"
 ],
 "4337": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next/records/first.txt",
  "8c24b4187b0169fc53b5d488e213e1a4755c8feec57ca2634639e0a95765a978"
 ],
 "4342": [
  "cl_mainline_coord_resume_20261226\\takeover\\P09_READER_FIELD_29I_r2.md",
  "1a3d53784da6668b067dde4e60f25429b41472b40da330d469a2551df58159b0"
 ],
 "4343": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P09_READER_FIELD_29I_r2.txt",
  "01904e10764f3d39d82a853b0cfd15f48571a9f0b0301546177e3ee79e6fbdf2"
 ],
 "4346": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/ab_p12_prereq_29i.sh",
  "819fd74aa18ecc4beabd229badd225e8555c0e67c7a46ab2fc58957e092358e5"
 ],
 "4347": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/PLAN_PREREQ_29I.md",
  "06fb2b61f869ebc481f35c47fb2adffb69cdef1d530e478146f1edb8a7ac3492"
 ],
 "4348": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/records/prereq_first.txt",
  "ef3177884eb8d61947d5d1ed0209ba582d215d92b5ac7e1c4989eed8a974464d"
 ],
 "4356": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/ab_p12_prereq_29i_r2.sh",
  "5ebea2b86c0786bef03acc0ef6c1534c1301afcba2e7fd49fb598d65a0cc683d"
 ],
 "4380": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/HANDOFF_P09_SUPPLY_29I_r2.md",
  "73676a49a5f303d05ffad0be81d9751c09f306a946a5d3b27af4683f03f3b37f"
 ],
 "4381": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/CLAIMS_HANDOFF_P09_SUPPLY_29I_r2.txt",
  "2ad2f48beaf5787e7b3fe3dd1c3a6e17a70070ae2f181dc3851342859fee9bc8"
 ],
 "4382": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/supply29i.py",
  "ffd2d810b250f9d543de76752061b1cd07ca6f4ce9d011b41a485330c306306f"
 ],
 "4383": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/field.diff",
  "8b40545a64227f63cf315b3b64c117ef594db7ba1567c8718b9e60d7bb8bef97"
 ],
 "4384": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/records/first.txt",
  "321c26248a49a3358fe8b7342b4dd93cfddd8bb55a37dd36a8be437de2008b21"
 ],
 "4385": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/check_supply.py",
  "190b22c9bc14c9f80d2078f945f2c615ef8282faec90e3ed08bb75b8fefdd3df"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in [4310,4302,4342,4380]:pair(j)

old=v[4346].splitlines(keepends=True)
r=v[4356].splitlines(keepends=True)
check('same AB payload',old[2:]==r[5:],True)
check('same executable',old[1].replace('-I -B','-IBS'),r[4])
check('envelope',r[:4],['#!/bin/sh\n','nvidia-smi --help >/dev/null 2>&1 || exit $?\n',"export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null\n",'ulimit -c 0 || exit $?\n'])
check('input excluded','data_opened' in v[4356] and 'input_digests_checked' in v[4356],True)
check('roles',len(ast.literal_eval(next(s.split('observed=')[1].split(' expected=')[0] for s in v[4348].splitlines() if s.startswith('metadata_roles:')))),12)
check('matching test bytes',pins['4385'][1],pins['4335'][1])
check('field-only',v[4382]==v[4334].replace('actual.package, actual.keys,','actual.package_sha, actual.key_sha,'),True)
check('reader',v[4384].splitlines()[:3],['ordered tuples and four fresh reads per purpose observed 16 expected 16','pending before parent return observed 0 expected 0','matching independent parent projection observed True expected True'])
check('ack tested',v[4384].strip().splitlines()[-1],'RESULT: PASS')
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
