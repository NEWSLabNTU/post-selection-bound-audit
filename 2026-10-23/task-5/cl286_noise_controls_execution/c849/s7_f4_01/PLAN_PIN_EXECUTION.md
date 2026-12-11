# Final local identity and syntax check

Before any SSH, pin_execution.py (SHA-256 d1538c055ba445371338b0f81dbd0857c1a874b19f183e12e519fe4f7d138bf6) compares each actual payload member to the builder's already saved manifest, then compiles Python source in memory using the deployment controller interpreter. It writes no bytecode and invokes no generated entry point. This verifies source availability and grammar, not runtime success. Any source mismatch or syntax rejection stops sending; no change to expected hashes is permitted after this check.

Positive: all manifest members match their recorded digest and source compiles. Negative control for wrong member/source/manifest has already been executed through the actual producer and both consumers under CONTRACT_PLAN.md. Those controls are credited, not repeated.
