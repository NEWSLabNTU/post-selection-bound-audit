# MTR staging arithmetic, 29N
Tier 0 - an arithmetic error would require an offline correction.
Action: none

Only limits.py (SHA-256 8c93ca9d867f3ae70802747355a1f4dc9b6d6e4b11aab49af5152d6332a0c1d2) will run, once with numeric defaults. No source ledger, cache, machine reading or prior rehearsal is an input. Command from this folder is python -IBS -X utf8 limits.py with the original streams in records/limits.txt and records/err.txt. Parameters are the old illustrative sizes in mtr_cache_29m/check_placement.py and either the two outstanding dev-08 estimates or no new charge for them. No recovery of occupied bytes is assumed.

Property P1. A four-byte allocation unit, one payload plus three side files of one byte each and one four-byte directory cost twenty bytes for one ledger. With six ledgers and fifteen available inodes on each volume, sixty bytes per volume must allow a maximum common body length of four. Reducing only the first volume by one byte must leave no plan for six positive bodies. This tests both rounding and whole-ledger placement, derived by integer arithmetic independently of actual machine availability. Other outputs are arithmetic estimates without pass criteria.
