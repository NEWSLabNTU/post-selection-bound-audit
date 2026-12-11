# CL286 controller stopped

remote launch failed: rc=1; P14_CAPACITY {"observed_free_bytes": 3012678225920, "expected_minimum_bytes": 1000000000000}
Traceback (most recent call last):
  File "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_02/cases/F2/p14_entry.py", line 7, in <module>
    raise SystemExit(T.main())
  File "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_02/cases/F2/amendment04/cl286_truth.py", line 1126, in main
    print('CL286_RPC ' + json.dumps(transport_operation(auth, cfg, args.transport_op, request), ensure_ascii=True))
  File "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_02/cases/F2/amendment04/cl286_truth.py", line 558, in transport_operation
    continuation_eligible(directory, expected)
  File "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_02/cases/F2/amendment04/cl286_truth.py", line 329, in continuation_eligible
    raise ValueError('completed/failed run cannot continue; inspect or attach instead')
ValueError: completed/failed run cannot continue; inspect or attach instead

Remote process was not signalled.
