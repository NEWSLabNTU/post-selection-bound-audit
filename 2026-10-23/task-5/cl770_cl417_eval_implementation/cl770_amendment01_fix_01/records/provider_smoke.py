"""Developer smoke for generated environment, before parent workflow acceptance."""
import importlib.util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from amendment01 import same_arm as S
from amendment01.sources import baseline
from amendment01.statistics import support_statistics
from amendment01.trigger import decide


def main():
    spec = importlib.util.spec_from_file_location("cl770_saved_fixture", ROOT / "tests/fixture_workflow.py")
    fixture = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fixture)
    runtime = S.Runtime.from_sources(ROOT.parents[1])
    d5, _ = baseline(ROOT.parents[1])
    for scenario, expected in (("append", True), ("no_append", False)):
        root = ROOT / "records/provider_smoke_01" / scenario
        desc = fixture.make_case(runtime, root, scenario)
        systems = []
        for arm, candidate in desc["first"].items():
            files = {name: root / relative for name, relative in desc["arm_files"]["20261007"][arm].items()}
            label_free = fixture.PROVIDER.label_free(runtime, candidate, files)
            gate = fixture.PROVIDER.f3(runtime, candidate, files)
            print(json.dumps(dict(scenario=scenario, arm=arm, observed=len(label_free["measurements"]["windows"]), expected=24)))
            assert len(label_free["measurements"]["windows"]) == 24
            print(json.dumps(dict(scenario=scenario, arm=arm, observed=gate["minimum_usability_gate"]["passed"], expected=True)))
            assert gate["minimum_usability_gate"]["passed"] is True
            identity = S.ArmIdentity(**{key: candidate[key] for key in ("arm", "seed", "native_run_id", "checkpoint_sha256")})
            claim = S.AccessLedger(root / "smoke_registry").claim(identity, "b" * 64)
            score, sliced = root / (arm + "_score"), root / (arm + "_slice")
            S.score_and_store(runtime, identity, claim, files["ledger"], files["cache"], "synthetic-provider",
                lambda: fixture.PROVIDER.truth(candidate, files, "scoring"), score,
                synthetic_scorer=fixture.PROVIDER.SCORER, synthetic_scorer_identity=S.digest(ROOT / "synthetic/provider.py"))
            S.convert_and_reconcile(runtime, identity, score, files["cache"], files["features"], S.load(files["metadata"]), sliced)
            systems.append(S.load(sliced / "window_metrics.json"))
        data = {name: S.load(root / relative) for name, relative in desc["data"].items()}
        stats = support_statistics(systems, data["authority"], data["roster"], data["identity_fields"], d5)
        intervals = {metric: stats[metric]["first_original"]["bands"]["e"] for metric in ("J", "H", "Hdel")}
        result = decide(intervals, "ready")
        print(json.dumps(dict(scenario=scenario, observed=result["append"], expected=expected, intervals=intervals)))
        assert result["append"] is expected
    print("PROVIDER_SMOKE_PASS")


if __name__ == "__main__":
    main()
