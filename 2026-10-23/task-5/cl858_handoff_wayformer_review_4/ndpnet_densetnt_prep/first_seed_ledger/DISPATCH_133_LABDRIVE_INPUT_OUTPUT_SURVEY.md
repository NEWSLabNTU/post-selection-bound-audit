# First-seed ledger on 133 — lab-drive access and storage disposition

Tier 1 - An incorrect mount or destination can bind a later run to the wrong input or exhaust its output volume. Recover by identifying the actual filesystem and canonical project artifacts before compute [C01][C02].
Action: read-only

Return one evidence-backed placement decision for the first completed WOMD seed. This is a storage survey on 118 and 133 under the thsxw account. The owner has paused inference. Keep the existing first-seed production assignment pending on **both** hosts until the coordinator releases it separately. Carry this disposition alongside the earlier dispatch [C03][N01].

### 118 — establish the reference

Use the existing SSH transport. Inspect the live mount containing /home/thsxw/labdrive_home and its project subdirectory ndpnet_densetnt_evalprep_20261203. Record the actual source, account, remote root, target, filesystem type and options relevant to reproducing access. Identify the mount client, invocation or configuration from narrowly scoped mount metadata and any identifiable thsxw-owned launcher/unit or matching configuration entry. Distinguish the observed live mount from a reconstructed command. Identify the authentication mechanism to the extent evidenced. Omit private keys, tokens and passwords from commands and evidence; do not copy credentials [N01].

Locate native_history_complete_v1.tar on the project drive. Bind its exact path, size and accepted SHA from the r5 archive receipt; identify the extracted 118 native_v1 root, its windows.jsonl digest and relative payload layout. The accepted archive is 2,661,324,800 bytes; the reviewed input has 5,858 windows, native history/map and the registered action order. Reuse its accepted readback [C01][C02]. List both candidate terminal checkpoint source paths from C03 and the route by which the eventual selected checkpoint and its SHA could reach 133. If the seed is undecided, keep those paths conditional [C03][N01].

### 133 — test the same route as this account

Inspect thsxw’s actual mounts, the backing filesystem for candidate mountpoints, mount-client availability and the existing account-level authentication route. If already mounted, verify that the project directory and accepted archive are readable through it. If absent, a read-only noninteractive connection to the exact verified NAS account/endpoint from 118 using already configured 133 credentials is in scope. Retain existing host-key verification. If authenticated, inspect the named project archive and parent attributes using a supported read-only operation. Identify whether the observed method can be reused, which path mapping would apply and which step remains. A successful SSH login alone establishes neither a live mount nor the ability to write the ledger. An absent configuration is a valid result [N01].

Query the relevant mounts, df in bytes, directory ownership/access and available account quota where exposed. Inspect /home/thsxw, /mnt/p5plus and an identified thsxw-approved project directory on the root NVMe if one exists. A directory under /mnt may simply be backed by /. Another user’s mount is outside the project route. Record the observed 133 paths for the accepted input archive, the extracted native_v1 directory consumed by the adapter, the selected checkpoint and the proposed ledger parent/child. Mark each as observed readable, mapped but pending placement, or unavailable. Identify whether the native archive can be streamed from NAS and extracted locally later, or whether an existing extracted copy is accessible [C01][C02][N01].

Recommend **one** output route: direct project lab drive if suitable for the SQLite writer, or a project-owned local volume with sufficient usable space for the complete active database and its journal, followed by later publication to the project drive. Separate local working space from durable archive space. The reference estimate is 40.54 GB decimal for 3,299,254 prediction rows per seed; account also for any input staging on the same volume. Give measured free bytes, known quota, permissions and relevant evidence for SQLite locking on the proposed filesystem; mark unmeasured write/locking behavior as unverified. Production creates a new output directory [C03]. Record any existing destination without modifying it [C02][C03][N01].

### Handback and limits

Return an English placement note plus compact timestamped evidence under the local first_seed_ledger directory. Include a source → 133 input/working path → durable ledger path mapping, separate conclusions for NAS feasibility, current input readability and output suitability, and the smallest outstanding action if any. When 133 needs a new mount, give the proposed user-level command or prerequisites based on the 118 evidence for later authorization. No mounting, persistent configuration changes, transfer, extraction, test writes, checkpoint loading, inference or training in this survey. GPU/runtime validation belongs to later inference preparation. Scope is the two named hosts plus a read-only query of the verified NAS endpoint from 133. No recursive searches of shared storage or access to evaluation futures [N01]. Use research-core and the [CL635 discipline](../../../cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md) after its separator [C04].

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor
READ | pc | T5\cl635_skills_release_active
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
READ | 118 | /proc/self/mountinfo
READ | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203
READ | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
READ | 118 | /home/thsxw
READ | 118 | /etc/fstab
READ | 133 | /proc/self/mountinfo
READ | 133 | /etc/fstab
READ | 133 | /home/thsxw
READ | 133 | /mnt/p5plus
READ | 133 | /mnt/nas
READ | 133 | /mnt/newslab_nas
READ | 133 | / # filesystem and named project path metadata [N01]
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\DELIVERY_WOMD_NATIVE_INPUTS_SHARED_ACTIONS_COMPLETE_r5.md | a6a7e9d1ede1890a8900fed7a9a053f5a69b9188296ff061c1de7a35b834f931
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\REVIEW_WOMD_AB_R5.md | a8c80c6c2d72dae98a9bf2f739890415f07b7c596ac6cf11d314a68e997a90a6
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DISPATCH_FIRST_COMPLETED_SEED_LABEL_FREE_LEDGER.md | 5866428788adc007811b4e583db688d3b4789ace6d8c90151ef951c26f81b05f
C04 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | Owner's storage-only scope, disposition and requested evidence.
```
