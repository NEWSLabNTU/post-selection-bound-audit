# CL286 controller stopped

remote launch failed: rc=1; S6_REAL_CAPACITY {"path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01", "free": 2866090717184, "minimum": 1000000000000}
S6_REAL_CAPACITY {"path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data", "free": 2866090717184, "minimum": 1000000000000}
Traceback (most recent call last):
  File "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/p14_entry.py", line 7, in <module>
    raise SystemExit(T.main())
  File "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/amendment04/cl286_truth.py", line 1129, in main
    print('CL286_RPC ' + json.dumps(transport_operation(auth, cfg, args.transport_op, request), ensure_ascii=True))
  File "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/amendment04/cl286_truth.py", line 558, in transport_operation
    continuation_eligible(directory, expected)
  File "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/amendment04/cl286_truth.py", line 329, in continuation_eligible
    raise ValueError('completed/failed run cannot continue; inspect or attach instead')
ValueError: completed/failed run cannot continue; inspect or attach instead

Remote process was not signalled.
