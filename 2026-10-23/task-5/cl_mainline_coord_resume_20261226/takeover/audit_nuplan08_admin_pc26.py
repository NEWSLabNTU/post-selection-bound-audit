"""Scope: local administrative handback only. No new station calls, no scientific outputs."""
from pathlib import Path
from hashlib import sha256
PINS={
 "C01": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_NUPLAN_RETURN_20261226.txt",
  "cc4eef50ff09c5ea19ab612325580eeef4bc047988aee7518cd32df4517a48ca"
 ],
 "C02": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_NUPLAN_RETURN_20261226.md",
  "52355b782980b20b9d2a27c150b5396b95d9095969d54483c7db7cd7f1ef44d8"
 ],
 "C03": [
  "cl1332_mtr_nuplan_118\\return08_20261226_pc01\\CLAIMS_HANDOFF_MTR_NUPLAN08_CAUSE_20261226.txt",
  "2f90adb567304bfaafd210348ea8be3ed4a495eedde445e1a6eb449cc2e4898e"
 ],
 "C04": [
  "cl1332_mtr_nuplan_118\\return08_20261226_pc01\\HANDOFF_MTR_NUPLAN08_CAUSE_20261226.md",
  "b664ec60cf682320722fd49fee68020255d9ec41034d0c0b510085bb7c1eb004"
 ],
 "C05": [
  "cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26203606.txt",
  "e81ee12c649dff0a851d458b8d8df619c28eec11a79f7f636a00d6e2dbfed955"
 ],
 "C06": [
  "cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26205620.txt",
  "254debcedfb5ade56dcc3a5f4437608e4e2122c156f72839f2f66d1b8817447d"
 ],
 "C07": [
  "cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26211635.txt",
  "fdf53d8193f4c9794630d54b478117bd15f0c32b03af6ced36e0a434c1da93c1"
 ],
 "C08": [
  "cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26213648.txt",
  "3d23952becc2aa1df11b4f3c03e0e772651b0b05e4fb1b8400206d6875be0180"
 ],
 "C09": [
  "cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26215702.txt",
  "0f6a9c8bf23199531ca20351f4ed72646f9c67cfaa17e091eb23d352a4206c97"
 ],
 "C10": [
  "cl1332_mtr_nuplan_118\\return08_20261226_pc02\\records\\after_26201552.txt",
  "6e32d3b915622e299a1eaa8eabfa32e297328b4b1e291c1ac0639ee0a99c18cc"
 ],
 "C11": [
  "cl1332_mtr_nuplan_118\\return08_20261226_pc02\\records\\after_26203606.txt",
  "5cc31696d3aa70cb952505021a0a99c0d180800d098c5702379efb19bbcf0fc4"
 ],
 "C12": [
  "cl1332_mtr_nuplan_118\\return08_20261226_pc02\\records\\after_26205620.txt",
  "7fca91a39e38e573656d659c170e248d8f15d7120b36a0d3419076412a2f5577"
 ],
 "C13": [
  "cl1332_mtr_nuplan_118\\return08_20261226_pc02\\records\\after_26211635.txt",
  "4ba32c42c8469f9bc17f8a9a1a788927b4ddc29de719f9d5fd2a58020438d790"
 ],
 "C14": [
  "cl1332_mtr_nuplan_118\\return08_20261226_pc02\\records\\after_26213648.txt",
  "32b6995021aa16b36737c22020bd86107cc69cc9470d3fc4a84feb8451aad849"
 ],
 "C15": [
  "cl1332_mtr_nuplan_118\\return08_20261226_pc02\\increment08.py",
  "9a7392e3aff7a11abf4a1402123b13cd71a9bdfd972ec36e1818ee5c1a73c3d9"
 ],
 "C16": [
  "cl1332_mtr_nuplan_118\\return08_20261226_pc02\\SCOPE_INCREMENT08.md",
  "8e5f5dd0d41ea640dc94e6a15f8171e832337ee24a294b9edfd66c6ec256aea1"
 ],
 "C17": [
  "cl1332_mtr_nuplan_118\\return08_20261226_pc01\\collect08.py",
  "c2ff3f3ec6e0377dadf4e9a9ba8667e1b8e24a0291d34adefd89ee115b8c9009"
 ],
 "C18": [
  "cl1332_mtr_nuplan_118\\return08_20261226_pc01\\scan08.py",
  "1a35b957b10ad2f596f5ed1aa7a909fc33a8c979f84530fb8462761b1d4d4e36"
 ],
 "C19": [
  "cl1332_mtr_nuplan_118\\return08_20261226_pc02\\scan_increment08.py",
  "0f40982362d77c52b476ada14aa4b3ad1a90c88ad270d2e236d8c154013bf75d"
 ],
 "C20": [
  "cl1332_mtr_nuplan_118\\return08_20261226_pc02\\records\\scan01.txt",
  "60d43a3c0f1121a3fa5228a4eddba2a626951abf705570bd03ef75af6d9bba2d"
 ],
 "C60": [
  "cl1332_mtr_nuplan_118\\return08_20261226_pc02\\HANDOFF_MTR_NUPLAN08_CAUSE_END_20261226.md",
  "dd9f546de45c9b67f586c9a9308228c6812fa41f0526861bb37fe1ba7031209b"
 ],
 "C61": [
  "cl1332_mtr_nuplan_118\\return08_20261226_pc02\\CLAIMS_HANDOFF_MTR_NUPLAN08_CAUSE_END_20261226.txt",
  "caa2f8e7ef7d5919eaeb6db97771ac1930f477fc10b816e1c89e0248b5cc3a38"
 ]
}
expected = '990e1095b3395748accaea282134a53c386d444a7ab5fd72cb34a5fd268652ff'
def check(label, actual, reference):
    print(label, 'actual', repr(actual), 'expected', repr(reference),flush=True)
    if actual!=reference: raise SystemExit(1)
def main():
    docs={}
    for k,(path,h) in PINS.items():
        b=Path(path).read_bytes()
        check(k+' '+path,sha256(b).hexdigest(),h)
        if k in ['C01','C03','C61','C05','C06','C07','C08','C09']:
            docs[k]=b.decode('utf-8-sig').splitlines()
    for p,q in [('C01','C02'),('C03','C04'),('C61','C60')]:
        check(p+' body',docs[p][1],'draft sha256 after fill: '+PINS[q][1])
        check(p+' tail',docs[p][-1],'RESULT: PASS')
    for k in ['C05','C06','C07','C08','C09']:
        a=docs[k]
        check(k+' script',a[2],'SCRIPT_SHA256 '+expected)
        check(k+' observe',(a.count('AFTER08_END'),a.count('SSH_EXIT 0')),(1,1))
    a=docs['C09']
    for line,s in [(103,'20:57:20+08:00 PART_08 exit 0 waits 0 failures 0'),(105,'21:43:29+08:00 PART_09 exit 0 waits 0 failures 0'),(107,'21:44:32+08:00 PART_10 exit 0 waits 0 failures 0'),(108,'21:44:32+08:00 CAUSE_END s08 JUDGE_EXIT 0'),(16,'21:44:32+08:00 AFTER_END CAUSE_EXIT 0')]:
        check('C09 line '+str(line),a[line-1],'2026-12-26T'+s)
    check('C09 SEPARATE MERGE_EXIT',sum('MERGE_EXIT' in l for l in a),0)
    print('PASS limited to administrative close. No judge or merge payload inspected.')
if __name__=='__main__': main()
