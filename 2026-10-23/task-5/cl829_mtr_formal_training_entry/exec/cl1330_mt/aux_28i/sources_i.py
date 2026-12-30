"""Administrative deltas only. No raw logs or former refused packages."""
from pathlib import Path
from datetime import datetime
from hashlib import sha256
import re,sys
from start_i import root,base,eq,bind
items={int(k):v for k,v in {
 "10": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\DELIVERY_MTR_WOMD_28H.md",
  "debcfc3341bab79e99ec08cd47b7ba707f3366bf44f931ca4e5826b111966e11"
 ],
 "11": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\CLAIMS_DELIVERY_MTR_WOMD_28H.txt",
  "5486f1cdb0142a348704d988bb573ab53811dddbd6321faf0d8a67d48ea92ac8"
 ],
 "12": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py",
  "527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"
 ],
 "13": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py",
  "409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046"
 ],
 "14": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\segments.py",
  "2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09"
 ],
 "15": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\reduce_remaining28.py",
  "c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5"
 ],
 "16": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\HANDOFF_REMAINING_28.md",
  "d37643b6cc2ae7125403743e227eafc393cc2e21a77853dbf5eae8e189a8fa8e"
 ],
 "17": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\CLAIMS_HANDOFF_REMAINING_28.txt",
  "3c347fb904cd0222fcd0a8df233f07f757a7854f214724035686ddcb2c037e65"
 ],
 "18": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\speed27.py",
  "40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0"
 ],
 "19": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\HANDOFF_VISIT_27.md",
  "7bb4ce34203741b0f180aa836a7adfc56a343f1a999f4c6d91a9872869764cac"
 ],
 "20": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_HANDOFF_VISIT_27.txt",
  "9feed2db8cdc0d01aace8649096cf7de607239c886cef9e204f9fb7c80d5f5c1"
 ],
 "21": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\w21_sources_28h.tsv",
  "d39500f64d4a2b252948ec89e93def77a4ff9165e5a0c01d205b128c403a416f"
 ],
 "22": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\a03_sources_28h.tsv",
  "38a99b13cb321ce0f512b129da59e695dd7f6bc28a82f60609cf8b86999db503"
 ],
 "23": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\ROOT_VERSION_HANDOFF_28.md",
  "264f021164b08259ae0e468b570f5d454122164f715cb3c43b432dffc119fda3"
 ],
 "24": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\CLAIMS_ROOT_VERSION_HANDOFF_28.txt",
  "a68e60a9e4853481e2c3aceda53af54f65a64f49e2c8fcf68d7d4450ca685f35"
 ],
 "25": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\RELAY_AND_PATH_28.md",
  "3397e9f51d306ee42c98b30b1b5b9d532fad74633e8879cb1e5c55607dfe880f"
 ],
 "26": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\CLAIMS_RELAY_AND_PATH_28.txt",
  "6709752846b30a5cd100870ef085b13528f5ca4b2ee5e49b05c150a7605f7aab"
 ],
 "27": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_tail.py",
  "129e5e0926837f970860fca8bfba20cdfdffc89327d7cc47f7e86ea802ec1005"
 ],
 "28": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\source_cg.py",
  "5c2e3e3900cab40e9347c0ec10cab0693a4312063465bbd57977a32fa0eb577b"
 ],
 "29": [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIVED_MTR_SCG_12749_20261227.md",
  "63005c08ea731c19e284e5b3704668ef6d976a29ec78dc33d38baa91011591e0"
 ],
 "30": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIVED_MTR_SCG_12749_20261227.txt",
  "dbf8844b74d58ecd67f0886c70f2590825b9c0c2f6473327a7125c28183c305c"
 ],
 "31": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28d\\HANDOFF_MTR_WOMD_A04_28D.md",
  "de771827df93a931aa488b3df32207243ab3fb3077e65d0643cec0eb402221d9"
 ],
 "32": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28d\\CLAIMS_HANDOFF_MTR_WOMD_A04_28D.txt",
  "142a84441f1671f3556959eea8dc42d8f690ad798b1f5e63c283d88ccf6c0c3e"
 ],
 "33": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_am2_pc28\\W21_AM2_28.tsv",
  "6bb2db7516a43b1a1e91f4c17e7c6840093fcdb9d57279a0959c0807503a21d7"
 ],
 "34": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\peer28.py",
  "64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d"
 ],
 "35": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\ledger41.py",
  "94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24"
 ],
 "36": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\native.py",
  "93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d"
 ],
 "37": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\response_table\\read_mtr.py",
  "4ceffb614b5dcb674d94b16dd12aee0e33c52c633a09709151e12380690af7a1"
 ],
 "38": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\aux_mt_28.json",
  "82d3b341651bd99f79b2cf70427a7e7f050b2fb493aa9d1c87e589addaab3792"
 ],
 "39": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\start_i.py",
  "a7940ff211867e9ab80cbda2d4ef59bd5013df1ea2ce4d177e8e68e5480de8dc"
 ],
 "40": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\start_i.txt",
  "b4f21ffa905a0f3274c54fe71c7c6a401bc4661a764aab6e332e77d690b3c3aa"
 ],
 "41": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\rows_i.py",
  "059a667ba19377e488553e6c2329f59c071d5e7d93ef1f3609cd5413007183b1"
 ],
 "42": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\rows_i.txt",
  "c1e78ceee1a9b84ec4c6d008aa1ac755938e238b6a280e6fc7f2d255e5ed742e"
 ]
}.items()}
def self_check(where):
    eq(where,sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
self_check("script before")
print("local",datetime.now().astimezone().isoformat())
bodies={}
pairs={17,20,24,26,30,32}
for k in sorted(items,key=lambda i:(i not in pairs,i)):
    p,h=items[k]
    lines=bind(root/p,h)
    if k in pairs:
        eq(str(k)+" last",lines[-1],"RESULT: PASS")
        eq(str(k)+" filled",[line for line in lines if line.startswith("draft sha256 after fill:")],
           ["draft sha256 after fill: "+items[k-1][1]])
    if k in (10,16,19,23,29,31):bodies[k]=lines
for src,ids in ((10,(21,22,31,32,33,38)),(16,(12,13,14,15,18,29,30,34)),(19,(27,28)),(29,(27,)),(31,(35,36,37))):
    for k in ids:
        p,h=items[k]
        match=" | T5"+chr(92)+p+" | "+h
        eq(f"C{src} signs C{k}",any(s.endswith(match) for s in bodies[src]),True)
print("A11 receipt 12749, administrative extent only")
print("line 16",*[s for s in bodies[29][15].split("。") if "原生单换上界" in s and not re.search(r"[0-9/\\]",s)])
print("28H prior handoff comparison cutoff, ordinary names only")
m=base.parent
for folder,source in [(m.parent/'cl1314_mt',10),(m,10),(m/'response_table',10),
                      (m/'first_read_fields',10),(m/'first_read_final',10),(m/'first_read_two_kept',10),
                      (m/'order139s07',10),(m/'order139s08',10),(m/'tail08',10),
                      (m/'terminal08',10),(m/'link08prod',10),(m/'first_read_pre06',23),
                      (m/'first_read_pre06/site241',23)]:
    cutoff=(root/items[source][0]).stat().st_mtime_ns
    print("scope",folder.relative_to(root),"after",datetime.fromtimestamp(cutoff/1e9).astimezone().isoformat(),
          "observation only, names of ordinary administrative updates")
    names=[]
    for prefix in ("RECEIPT","ACCEPT","HANDOFF","DELIVERY","DISPATCH","NOTE","REPORT","ISSUE","REVIEW","ORDER","SIGNOFF","ADMIN"):
        for p in folder.glob(prefix+"*"):
            if p.suffix.lower() not in (".md",".txt") or re.search("reject|refus|stop|fail|hold|sealed|private|diag|raw|truth|protected|prior|log|ticket|secret",p.name,re.I):
                continue
            if p.is_file() and p.stat().st_mtime_ns>cutoff:
                names.append(p.name)
    print("delta",sorted(set(names)))
self_check("script after")
