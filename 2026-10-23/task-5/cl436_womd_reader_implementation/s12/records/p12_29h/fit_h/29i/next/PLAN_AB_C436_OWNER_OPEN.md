# AutoBot CL436 C4513 supervisor substitution

Tier 1 - Local byte and import check for the patched common supervisor.
Action: none

Fixed candidate autobot_c436_owner_r2.py SHA-256 3ccc6ddeeadb747d71d5ba6b535a7b470cb40fac82cd10ec8280fa43f99e26c3 and check_autobot_c436_owner_open.py SHA-256 944c54929942c468f7a2fbc9f6ec53a16438916679bef10b861c038cdba88283.

| Comparison | Positive | One change rejected |
|---|---|---|
| Exactly two local pin substitutions | From C4501 name and digest to C4513 name and digest. Every executable owner byte beyond those pins remains identical | Old supervisor digest under the new name |
| Exact loader | Isolated import of supervise_p12_open and its verified SHA | Any origin or digest mismatch fails at the preserved byte guard |
| Administrative timing | C4513 has one fdopen before owner, one write after owner and one common after_wait after child exit | The old fdopen location fails the same ordering condition |

Run the new source and import check once and keep both streams and exit. No worker, owner, fake profile, read or scientific stage is called. Existing C4501 local owner callback evidence and the common author's C4513 open-order evidence are reused.
