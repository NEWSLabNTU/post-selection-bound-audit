# rcharv5tools02 receipt-v6 tool upload request v1 (unapproved)

Status: `LOCAL_PREPARED / PENDING_CLAUDE_REVIEW / UNAPPROVED / DO_NOT_EXECUTE`.

This request would cover one future `rcharv5tools02 control-upload` only. It
does not authorize a server connection in its present state. The target is the
new directory
`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v5_v2`.
If the directory, any final file, or any partial file already exists, the
action must fail without cleanup, overwrite, retry, or fallback.

## Fixed local bindings

- gate v10: `be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b`
- runner v5: `a5ea0feb08d777d238444cae920f343eee6741ddaa652d9d797b957fe72e1576`
- driver v14: `9808aaceaf44e31c3807414dff903430b58085081133a7346287e75fb44f8ce8`
- plan: `4254c1d9a24ae1fd7f768f634c4af4d12c630e57bceacabf49fa5bbcc56cfeec`
- upload script: `14ec42ba847ded3a74cfd16a307931f2fbf66d63c687a91941d180c99b64e72b`, `175,505 B`
- upload manifest: `4e4a808b825fd94a710fd2b6bb0fad3fb6f47176ba269889694a8ed0023bc28f`
- receipt v6: `03d37853e80be5528a71c34dc318bc37da4cc516b8d1db3aa29b5d592448d191`

The future approval must bind the new Claude review response and the current
facts for the other mainline, occupancy hold, VPN, and wake state. No such
approval is supplied by this request.

## File closure and acceptance

The upload contains 13 files: formula v4/v5; worker v14/v13/v12/v11;
supervisor v11/v10/v9; receipt v6/v5/v4/v3. Worker v14 and supervisor v11 are
unchanged because they load the receipt from the per-parent request's
path/SHA pin; no code-level receipt SHA is embedded in either file. Receipt
v6 is the only functional code change and exposes the three-argument `run`
API while delegating all validation to the exact pinned receipt v5 chain.

Before its first server write, the script waits up to 1,800 seconds for the
unchanged four hard gates. On release, it creates the new directory and
receives every file through a unique `.partial`, verifies SHA-256, mode `400`
and single hard link, then atomically renames it. The directory becomes mode
`500`. Acceptance requires exactly 13 `FINAL path sha mode=400 nlink=1`
records and empty stderr.

The only future runner command is:

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v5.py' 'rcharv5tools02' 'control-upload'
```

Only that exact command may later receive host network permission. The gate
must be closed immediately after it returns, before evidence is interpreted.
Failure, disconnect, timeout, or unknown state retains the future hold and
does not retry, clean, reconnect, or fall back to `scaleout_rchar_v5_v1`.

This request does not authorize batch extraction, real-data access, GPU use,
training, K, A4, a retry of either FAILED_PRESERVED parent, or any other
server action.

