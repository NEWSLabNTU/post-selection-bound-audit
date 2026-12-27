"""E-2 only. This process never imports the outcome reader."""
import ledger
from pathlib import Path

home=Path(__file__).resolve().parents[4]
src=home/"cl993_ndpnet_densetnt_seed08_ledger_criticalpath"
p=home/"cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work"
native=p/"final_evidence_r4/native/windows.jsonl"
cache=p/"indexes/cache/WINDOWS.jsonl"
roster=ledger.roster(native,cache)
for k in (20261006,20261007,20261008):
    folder=src/"dense_s0pre118/rows"
    ledger.extraction(folder/f"s0_rows_{k}.gz",folder/f"s0_meta_{k}.json",
        src/f"dense_x118/records/s0pre_fetch133_{k}.txt",roster,native,k)
print("RESULT: PASS")
