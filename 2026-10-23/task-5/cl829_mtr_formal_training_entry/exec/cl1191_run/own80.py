"""Who has which of the 80 rows, from the stored reading of 139, the queue of 133 and the log of the eight rows on 241. usage: python -I -B own80.py READ_139 READ_133 REP_241"""
import re, sys
from collections import Counter
t9, t3, t1 = (open(p, encoding="utf-8", errors="replace").read().splitlines() for p in sys.argv[1:4])
table = [x[10:].replace(" ", "__") for x in t9 if x.startswith("SHARE_ROW ")]; own = [x.split(" ")[1:4] for x in t9 if x.startswith("SC ")]
names = [o[0] for o in own]; print("OWN table %d rows, %d different ; claimed %d, %d different, all in the table %s ; free %d" % (len(table), len(set(table)), len(names), len(set(names)), set(names) <= set(table), len(table) - len(names)))
print("OWN by host", dict(Counter(o[2] for o in own)), "; tokens all different", len({o[1] for o in own}) == len(own))
r8 = sorted(o[0] for o in own if o[2] == "241"); print("OWN 241 has", len(r8), "rows, all of 06 amp3_3p0m:", all(x.startswith("06__amp3_3p0m__") for x in r8))
done = {m.group(1) for x in t1 for m in [re.search(r" ZQ_VERIFIED verify_(06__amp3\S+) SEG_VERIFIED ", x)] if m}; chk = {m.group(1) for x in t1 for m in [re.search(r" ZQ_STEP_END hostcheck_(06__amp3\S+) rc 0 HOST_CHECK PASS .*\"argmax_probs_flips_total\": 0,", x)] if m}
print("OWN 241 verified %d, host checks passed %d, the same eight rows as claimed %s" % (len(done), len(chk), sorted(done) == sorted(chk) == r8))
c3 = {"%s__%s__%s" % m.groups() for x in t3 for m in [re.search(r" SQ_COMPUTED shared (\S+) (\S+) (\S+) ", x)] if m}; o3 = {o[0] for o in own if o[2] == "133"}; print("OWN 133 claimed %d, computed %d, claimed and not finished: %s ; computed by both hosts %d" % (len(o3), len(c3), sorted(o3 - c3), len(c3 & done)))
print("OWN free rows:", dict(Counter(re.sub(r"__seg.*", "", x) for x in table if x not in names)))
