# Supplement 09 transfer acceptance

The 241 probe passed in receipt 4951 on `thsxw@140.112.28.100:/home`, SSHFS device 0:90, mount ID 1133. Audit 4952 found two owned CL739 computations whose declared timing file was absent during their current tries. The transfer waits while owned compute or the identified CL739/registered training entry is present. A wait event records the PIDs. The file timer subtracts quiet-slot waits. It uses one idle I/O, CPU-only worker with a 48 MiB/s copy/readback cap in quiet slots.

| Property | Bound check or request | Expected result and single-field counterexample |
| --- | --- | --- |
| Source manifest | `womd_source_manifest.json` `da5b9fd62e896e899d59790ede22c8adc6200151582813c9f23996e2376421d1` | Exactly 100 certified training shards, 300 files, 486,991 records and 207,770,522,588 bytes. One changed per-file byte count fails the binding. |
| Mount identity and scope | `womd_owner_mount_241.py` `e37132da305ebf93c53896e1fe4e6688e8bf258b1c0d2d42b81b4d546da364de` | Check the named SSHFS source and mounted device before activity. Changing the mount ID or source causes a stop without falling back to an underlying local path. |
| Pilot before remaining writes | `launch_womd_trial_241.sh` `7ba062bf1c9b327465dd8e99a2415d99680b80e07d7687a661292af1f966448a` | One entire source shard returns three source and mounted readback SHA matches, separate write/readback times, and success status. One corrupt destination byte fails that attempt. |
| Full-source completeness | `launch_womd_full_241.sh` `03302579c1b769c29af8f72e02faee97e0d6bdaebc79732d94093299a1117c14` | A pilot success plus 300 certified source-equal destination paths permits publication. A missing pilot receipt or changed source identity prevents entry. |
| Resume and stop | same source executable | Existing certified names are kept. An unverified occupied name is followed by an exclusive retry name. A repeated destination mismatch or a mount write error stops the route with retained partial evidence. |

Stage request SHA-256 `c0f2eda647d4e3e832c96c0dc662153b64861887ad8a248fb263922cc88eac80`. Status request SHA-256 `72529d9accadf49fbe73cb42bf51f6fb9b1576b40a9775bea91011a52cdab22f`. The first-stage and final landing certificate are scoped to the bound WOMD training source; evaluation artifacts are excluded from the manifest.
