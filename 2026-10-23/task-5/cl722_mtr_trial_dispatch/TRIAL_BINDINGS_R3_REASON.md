# CL722 trial binding revision 3 reason

Receipt 0059 failed when the generic subprocess check rejected `nvidia-smi -i 0` with status 14. Receipt 0060 captured the selected GPU table and the exact GPU 0 InfoROM warning. The GPU ruling establishes the narrow interpretation of that status. The revised guard reads the same three facts and accepts status 14 for that command only with the exact bound GPU 0 warning and valid selected-device telemetry. Other commands, statuses, warnings and device identities retain fail-closed handling.

The finalizer records the selected-query status and warning in the receiver input plan. The revised Phase B driver compares its fresh status and warning to that exact record before CUDA setup. All data, transfer, model, resource and scope bindings are retained. Receipt 0059 and both earlier script revisions are preserved.
