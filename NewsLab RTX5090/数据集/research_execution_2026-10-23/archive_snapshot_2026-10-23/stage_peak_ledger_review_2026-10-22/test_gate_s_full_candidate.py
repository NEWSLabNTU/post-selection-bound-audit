import hashlib, json, unittest
from pathlib import Path, PurePosixPath

ROOT=Path(__file__).resolve().parent
PLAN=ROOT/"GATE_S_FULL_PLAN_CANDIDATE_V0_1.json"

class FullPlanTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p=json.loads(PLAN.read_text(encoding="utf-8"))
        cls.c=json.loads((ROOT/"GATE_S_FULL_CONFIG_CANDIDATE_V0_1.json").read_text(encoding="utf-8"))
    def test_fixed_counts_and_unique_order(self):
        r=self.p["recordings"]
        self.assertEqual((len(r),sum(len(x["shards"]) for x in r),sum(x["input_bytes"] for x in r)),(710,6887,784_557_981_696))
        self.assertEqual([x["ordinal"] for x in r],list(range(1,711)))
        self.assertEqual(len({x["recording_id"] for x in r}),710)
    def test_shards_safe_and_close(self):
        for r in self.p["recordings"]:
            self.assertEqual(sum(x["bytes"] for x in r["shards"]),r["input_bytes"])
            for x in r["shards"]:
                q=PurePosixPath(x["member_path"])
                self.assertFalse(q.is_absolute()); self.assertNotIn("..",q.parts); self.assertEqual(q.suffix,".db")
    def test_exact_disjoint_project_paths(self):
        paths={k:PurePosixPath(v) for k,v in self.p["paths"].items()}
        root=paths["project_root"]
        for k,v in paths.items(): self.assertTrue(v==root or root in v.parents,(k,v))
        c,w,t=paths["code_root"],paths["writer_root"],paths["runtime_root"]
        self.assertEqual(len({c,w,t}),3)
        self.assertFalse(any(a in b.parents for a in (c,w,t) for b in (c,w,t) if a!=b))
    def test_budget_is_stop_not_sampling_change(self):
        b=self.p["budget_candidate"]
        self.assertEqual(b["logical_writer_hard_limit_bytes"],900_000_000_000)
        self.assertEqual(b["physical_observation_stop_bytes"],900_000_000_000)
        self.assertEqual(b["free_space_planning_charge_bytes"],945_000_000_000)
        self.assertEqual(b["df_low_water_bytes"],4_000_000_000_000)
        self.assertIn("stop whole run",b["on_limit"]); self.assertIn("never skip",b["on_limit"])
        self.assertFalse(self.p["conversion_identity"]["pilot_outputs_reused"])
    def test_canonical_hash_sidecar(self):
        canonical=json.dumps(self.p,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
        expected=(ROOT/"GATE_S_FULL_PLAN_CANDIDATE_V0_1.sha256").read_text().split()[0]
        self.assertEqual(hashlib.sha256(canonical).hexdigest(),expected)
        self.assertEqual(self.c["canonical_plan_sha256"],expected)
    def test_config_matches_plan_and_is_unapproved(self):
        b=self.p["budget_candidate"]
        self.assertEqual(self.c["status"],"USER_APPROVED_GATE_S_FULL_ONLY")
        self.assertEqual(self.c["logical_writer_hard_limit_bytes"],b["logical_writer_hard_limit_bytes"])
        self.assertEqual(self.c["physical_observation_stop_bytes"],b["physical_observation_stop_bytes"])
        self.assertEqual(self.c["free_space_planning_charge_bytes"],b["free_space_planning_charge_bytes"])
        self.assertEqual(self.c["nonwriter_stop_bytes"],b["nonwriter_stop_bytes"])
        self.assertEqual(self.c["free_space_checkpoint_low_water_bytes"],b["df_low_water_bytes"])

if __name__=="__main__": unittest.main()
