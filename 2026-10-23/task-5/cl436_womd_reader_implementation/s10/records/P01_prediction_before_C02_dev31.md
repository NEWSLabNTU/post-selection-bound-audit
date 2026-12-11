# P01: written before dev31 is built and before C02 is run on it

This is an inference from reading the source. It is not a check result.

1. `s10/check/c02_static_keys.py` (b3e5558a...) lines 41-47 collect every string constant of identifier shape and every
   keyword-argument name in five files, one of which is `womdr/projection_bindings.py`. Line 56 fails any such name that
   matches the writer's forbidden pattern, wherever the name is used.
2. Fix A (supplement 10A item 1) keeps the full release identity. Line 29 of that file therefore keeps the keyword
   `coordinate_system=COORDINATE_SYSTEM`.
3. Predicted result of the unchanged C02 on dev31: rc 1, with the same single name `coordinate_system`. This would not
   show whether the products still carry the key: C02 does not distinguish release-only names from product names.
4. My stop report (472b61fd...) proposed both fix A and the rerun as the pass condition. I did not see this conflict then.

What will be done: supplement 10A items 2 and 3 exactly as written. The key is not moved, respelled or built at run time,
and C02 is not edited. On a failure, stop (item 3).
