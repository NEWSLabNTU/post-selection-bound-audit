# CL286 controller stopped

remote poll failed: rc=1; ixture stderr drained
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
  File "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04/tests/fixture_entry.py", line 76, in <module>
    raise SystemExit(T.main())
  File "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/amendment04/cl286_truth.py", line 685, in main
    print('CL286_RPC ' + json.dumps(transport_operation(auth, cfg, args.transport_op, request), ensure_ascii=True))
  File "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/amendment04/cl286_truth.py", line 352, in transport_operation
    launch=launch, heartbeat=load(directory / 'heartbeat.json') if (directory / 'heartbeat.json').exists() else None,
  File "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/amendment04/cl286_runtime.py", line 32, in load
    with Path(path).open(encoding='utf-8') as stream:
  File "/usr/lib/python3.10/pathlib.py", line 1119, in open
    return self._accessor.open(self, mode, buffering, encoding, errors,
FileNotFoundError: [Errno 2] No such file or directory: '/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441/heartbeat.json'

Remote process was not signalled.
