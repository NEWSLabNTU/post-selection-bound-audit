# Amendment04 pre-review verification

The production sources in this directory are not frozen or deployed. The copied
package manifest is a predecessor placeholder and cannot authenticate the changed
sources. Use the external pre-review source inventory to identify the reviewed
bytes; create the new deployment manifest, archive, freeze and bindings v3 only
after independent review approves this diff.

`verified_local04.py` runs the inherited and lifecycle tests with local synthetic
inputs and stub SSH. `fullscale_local04.py` performs the registered 2915-window,
2455-replaceable-window synthetic rehearsal, then archives the local evidence.
`run_final04.py windows` exercises native Windows temporary journals and read-only
power queries. `function_scope04.py` records the allowed-function list and byte
digests of every predecessor function outside that list. `collect.py` maps all
1270 predecessor assertions and aggregates the final evidence.

The old release helpers were omitted from the new copy because they encode older
binding versions and pre-review deployment workflows. Their original files remain
unchanged under amendment03. No release helper is required by any inherited
acceptance assertion. After review, packaging can be performed externally from the
approved source inventory without changing these production sources. The review
report records the freeze/deployment gate and pending bindings-v3 work.

All files under `/tmp/cl286_amendment04_tests` are local test fixtures. They are
never production run directories. A fixture setup can be reused only before its
first remote-simulation launch and only if its copied production hashes match.
