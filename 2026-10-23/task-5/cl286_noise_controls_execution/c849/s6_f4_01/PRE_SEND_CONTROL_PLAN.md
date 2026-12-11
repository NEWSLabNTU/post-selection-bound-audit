# S6 desktop guard and path controls

This is the pre-send tooling portion of the S6 acceptance plan, recorded before executing its checks. No SSH is included.

Script: desktop_controls.py; SHA-256 e358da642ec270460aa065cca5ce6c2afdf78738c9b3fbc8aca3d58de946df0a.

1. S6 preparation item 4 requires the actual operational journal to be inaccessible before opening it. Positive: the generated synthetic baseline can be read. Negative: opening the actual protected journal path must raise the guard's exact PermissionError before filesystem access. This deliberate rejection is the prescribed negative control, not a tool bypass.
2. S6 preparation item 5 requires the candidate controller's own bounded_evidence checks for initial and continuation roots. Use each unchanged candidate's function, with each named case root and the existing 240-character predicate. Report each observed length. The function's rejection branch is the original source implementation; no path threshold is changed. No root is created.
3. The synthetic baseline has two numbered entries followed by unnumbered headings; each candidate's last_number must return 2. Operational journal bytes are never read or hashed.

Output: records/DESKTOP_CONTROLS.json. Any unexpected rejection stops this preparation check.
