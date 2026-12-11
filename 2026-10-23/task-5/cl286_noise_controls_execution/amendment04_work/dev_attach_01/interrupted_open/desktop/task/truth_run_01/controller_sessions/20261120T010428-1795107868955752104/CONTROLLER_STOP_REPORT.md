# CL286 controller stopped

remote launch failed: rc=1;  stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
fixture stderr drained
Traceback (most recent call last):
  File "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04/tests/fixture_entry.py", line 77, in <module>
    raise SystemExit(T.main())
  File "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_attach_01/interrupted_open/remote/amendment04/cl286_truth.py", line 692, in main
    print('CL286_RPC ' + json.dumps(transport_operation(auth, cfg, args.transport_op, request), ensure_ascii=True))
  File "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_attach_01/interrupted_open/remote/amendment04/cl286_truth.py", line 321, in transport_operation
    reject_incomplete_open(directory)
  File "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_attach_01/interrupted_open/remote/amendment04/cl286_truth.py", line 150, in reject_incomplete_open
    raise ValueError('opened role has no actual receipt; no automatic reopen: ' + marker.name)
ValueError: opened role has no actual receipt; no automatic reopen: A1.opened.json

Remote process was not signalled.
