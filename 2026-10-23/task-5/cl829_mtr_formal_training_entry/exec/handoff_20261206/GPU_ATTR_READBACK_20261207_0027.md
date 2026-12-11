# 241 GPU kernel-exec-timeout attribute and display state (read-only)

Recorded 2026-12-07 00:28 +0800 (clock read 00:27:38 in the preceding call). User request in this session: a read-only
query, without touching the running a0012, in one low-frequency connection. Source: call #6189 (00:27:18 +08), script
probe_gpu_exec_timeout.sh (001af86a), raw output cl131_post_seed2_tools/phase_b/ssh_log/6189_10.4.42.241/stdout.txt
(0c9fb4ea). The CUDA attributes were read through the driver API (cuInit, cuDeviceGetAttribute) with
CUDA_DEVICE_ORDER=PCI_BUS_ID; no context was created and nothing was allocated.

| | GPU0 | GPU1 |
|---|---|---|
| UUID | GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f | GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581 |
| Bus Id | 00000000:02:00.0 | 00000000:04:00.0 |
| Model | NVIDIA GeForce RTX 5090 (Blackwell) | NVIDIA GeForce RTX 5090 (Blackwell) |
| FB memory total / reserved | 32607 MiB / 458 MiB | 32607 MiB / 458 MiB |
| cuDeviceTotalMem | 33711521792 bytes | 33711521792 bytes |
| kernelExecTimeout (attribute 17) | 1 | 1 |
| Display Mode | "Requested functionality has been deprecated" | same |
| Display Attached | No | No |
| Display Active | Disabled | Disabled |
| Persistence Mode | Disabled | Disabled |
| Compute Mode | Default (attribute 20 = 0) | Default (attribute 20 = 0) |
| Memory used at 00:27 | 7927 MiB | 20816 MiB |
| Compute processes | 1446330 (4956 MiB), 1468702 (2938 MiB) | 1438838 (20786 MiB, a0012) |

Driver 610.57.04; CUDA 13.3 (cuDriverGetVersion 13030). On this driver the Display Mode field is deprecated; the
display_attached query field gives the same No.

Also listed (process names only): a gdm3 login session with Xorg (pid 1698, user gdm) and gnome-shell is running on
the host.

## Not established

- Which GPU, if any, the Xorg process holds. nvidia-smi's compute-app list does not show graphics processes, and this
  call did not read the plain nvidia-smi process table (type G) or Xorg's open files.
- Why kernelExecTimeout is 1 on both cards while neither card reports an attached or active display. That this
  attribute relates to the five a0006 to a0011 cudaErrorLaunchTimeout ends is plausible but not shown.
