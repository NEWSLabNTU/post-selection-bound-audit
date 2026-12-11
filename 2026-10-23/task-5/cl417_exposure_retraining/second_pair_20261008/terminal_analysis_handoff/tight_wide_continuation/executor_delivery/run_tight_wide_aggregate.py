"""Use the existing production reporting functions on the first pair's fixed support."""
import hashlib
import json
from pathlib import Path
import sys

w = Path(sys.argv[1])
out = Path(sys.argv[2])
c = w / "compute_input"
package = w / "package"
first = w / "formal_output"
sys.path.insert(0,str(package))
from formal_contract import check_package, json_pin
from amendment01 import reporting
from amendment01.reporting_helpers import shared_ids, support_coverage, point_support
from amendment01.sources import baseline
from amendment01.statistics import validate_systems


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ref(path, sha=None):
    return {"path":str(path),"sha256":sha if sha is not None else digest(path)}


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


check_package("e6aabd48b54292a0b322e8085335489f13c3f255f9af971976ab27bd007df500")
source = ref(package/"amendment01/reporting.py","79998131a54b01ba8f60f234014c0777baf4b633da324a0450c283756dca5f25")
check(digest(Path(source["path"]))==source["sha256"],"registered reporting module differs")
frozen_ref=ref(c/"decision_inputs/analysis_inputs.json","b246c3615c714a0120063f2784811fa7ae0937bffb8c87809f998c321dff2d9b")
frozen=json_pin(frozen_ref,readonly=True)
authority,roster,identity=(json_pin(frozen["projections"][k],readonly=True) for k in ("authority","roster","identity_fields"))
index_ref=ref(first/"first_pair_index.json","ff2b71235ae57c2cdd700698d48bf5c577a9ef76f1f578c600fb9a8cbd6558e3")
index=json_pin(index_ref,readonly=True)
systems,arms=[],{}
for arm in ("M_X","M_Y"):
    reconcile=ref(first/index[arm]["reconcile"]["path"],index[arm]["reconcile"]["sha256"])
    receipt=json_pin(reconcile,readonly=True)
    pin=receipt["artifacts"]["per_window"]
    window_ref=ref(first/pin["path"],pin["sha256"])
    systems.append(json_pin(window_ref,readonly=True))
    arms[arm]={"reconcile":reconcile,"per_window":window_ref}
validate_systems(systems,authority,roster,identity)
census_ref=ref(out/"inputs/CENSUS_SUMMARY.json")
census=json_pin(census_ref)
mask_ref=ref(out/"inputs/SAFE_HIT_KEYS.json",census["safe_hit_keys"]["sha256"])
matches=json_pin(mask_ref)
closed_ref=ref(out/"inputs/census_closed.json")
closed=json_pin(closed_ref)
check(closed["writers_closed"] and closed["rc"]==0,"243 writer closure differs")
check(set(matches)=={"tight","wide"},"registered masks missing")
for lvl in matches:
    check(set(matches[lvl])=={"m0","mX","mY"},"training membership masks missing")
    for name, windows in matches[lvl].items():
        total=sum(v["windows"]["verified_hit"]["count"] for v in census["census"][lvl]["list_results"][name]["blocks"].values())
        check(len(windows)==len(set(windows))==total and set(windows)<=set(authority),"verified hit keys differ")
check(set(matches["tight"]["m0"])<=set(matches["wide"]["m0"]),"m0 subset differs")
d5,reports=baseline(str(package/"upstream"))
metrics={}
for q in ("J","H","Hdel"):
    family=set(authority)
    original=shared_ids(systems,q)
    base_cov=support_coverage(authority,roster,identity,family,original,set(roster))
    original_tables,_=d5.daily_tables(*systems,roster,q)
    baseline_points={k:reports.point(original_tables,d5.CONTRASTS[k]) for k in ("e","e_X","e_Y","c")}
    result={}
    for level in ("tight","wide"):
        hits=set(matches[level]["m0"])
        kept=family-hits
        left,right=(reporting.subset(rows,kept) for rows in systems)
        tables,_=d5.daily_tables(left,right,roster,q)
        points={k:reports.point(tables,d5.CONTRASTS[k]) for k in ("e","e_X","e_Y","c")}
        effective=shared_ids((left,right),q)
        remaining=support_coverage(authority,roster,identity,kept,effective,set(roster))
        omitted_days=sorted({authority[w]["vehicle_day"] for w in original}
                            - {authority[w]["vehicle_day"] for w in effective})
        result[level]={"points_mm":points,"difference_from_original_mm":{
            k:points[k]-baseline_points[k] if points[k] is not None and baseline_points[k] is not None else None
            for k in points},"excluded_m0_windows":len(hits),"excluded_from_effective_pair_windows":len(hits&original),
            "excluded_effective_by_block":{
                b:sum(roster[authority[w]["vehicle_day"]]==b for w in hits&original)
                for b in ("X","Y","other")},
            "empty_days_from_removal":omitted_days,
            **point_support(points,remaining,d5.CONTRASTS)}
    metrics[q]={"original_points_mm":baseline_points,"original_support":base_cov,"exclusion":result}
binding={"frozen_inputs":frozen_ref,"projections":frozen["projections"],"first_pair_index":index_ref,
         "arms":arms,"census":census_ref,"safe_hit_keys":mask_ref,"census_writer_closed":closed_ref,
         "source":source,"adapter":ref(Path(__file__).resolve()),"interpreter":sys.version,"argv":sys.orig_argv}
result={"status":"complete","seed":20261007,"metric_unit":"mm","binding":binding,"metrics":metrics}
target=out/"TIGHT_WIDE_EXCLUSION.json"
with target.open("x",encoding="utf-8") as stream:
    json.dump(result,stream,ensure_ascii=False,allow_nan=False,sort_keys=True,indent=2)
    stream.write("\n")
print("TIGHT_WIDE_EXCLUSION",json.dumps(ref(target)),flush=True)
