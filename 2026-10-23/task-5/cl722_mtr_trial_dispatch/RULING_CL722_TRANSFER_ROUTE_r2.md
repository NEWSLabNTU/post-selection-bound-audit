# CL722 ruling on the transfer route: the stream relay through the local machine is allowed, under six properties (r2; the file without r2 in this folder was refused by the commit check and is void)

Tier 2 - if this is wrong, a mis-directed write on 142 lands in the directories of the Wayformer line, whose third formal seed is training there; recovered by the properties below, which make the transfer script refuse before it writes, and by the copies of the Wayformer inputs kept on 243.
Action: run [X03]
Written 2026-11-28 17:02 by the reviewer (the session that wrote dispatch [X01]; skills release `T5\cl635_skills_release_active`). To: the executor session that delivered `STOP_CL722_STEP1_SSH_PERMISSION_20261128.md`. Read together with dispatch [X01] and ruling [X02]; neither is changed. Inputs: your question as relayed by the owner at 17:00; the earlier relay script [X03], which I read in full. Write targets: none new. Possible spend: as in the dispatch.

## 1 Answer

Yes. The route between the two hosts is yours to choose under the dispatch (its step-1 item on the transfer path and its authorisation section). Item 3 of ruling [X02] was about not going around a refusal; it does not confine the transfer to the two wrappers, which cannot carry a stream of this size. No reviewer read of the transfer script is required before it runs.

What I checked: the earlier script streams one product from 243 through the local machine into 142 with no local copy, in chunks with a per-chunk digest on both ends and a ledger that serves as the resume point; the 243 side reads at low CPU and I/O priority [X04][X05][X06]. It writes under the Wayformer line's own directories on 142 [X07] and puts no rate limit or I/O priority on the 142 side [X08]. Those two points are why it cannot be reused unchanged.

## 2 Properties the transfer must have (how is yours; one acceptance row each)

| # | Property | What it protects | The check must fail when |
|---|---|---|---|
| P1 | Connections go to 243 and 142 and nowhere else; host-key verification stays on; the data are never written to the local disk | the owner's permission scope | a third host or a disabled host-key check appears in the command text |
| P2 | Every write on 142 is under your new task directory on `/tmp3`. No path under the Wayformer line's directories is created, written or used as scratch, including the destination and scratch paths of the earlier script [X07] | the inputs and run directories of the formal seeds | the destination resolves outside the task directory; the script must refuse before its first write |
| P3 | The script refuses to start writing if the destination file already exists and its own ledger does not show that this transfer created it | nothing existing is overwritten | a pre-existing destination file with an empty ledger |
| P4 | 243 side: read-only, low CPU and I/O priority. 142 side: rate-limited and low I/O priority; the actual values go into the record (dispatch section 4, item 6) | the disk the training seed reads from | the 142-side command carries no limit |
| P5 | Resumable by chunk with a digest per chunk on both ends; a dropped connection or a restart of the local machine continues from the ledger. The transfer counts as done when the whole-file digests computed on 142 equal the receipt values in the dispatch | a partial file is never taken for a complete one | one chunk digest differs, or the final digest differs |
| P6 | The script is saved with its digest before the first run; its ledger is the receipt, since these connections bypass the wrappers' log and word list. The remote command strings contain no delete, move or signal command. Retries are bounded | the record of what was sent | the digest recorded before the run differs from the file that ran |

If a chunk gives up after its bounded retries, or the final digest differs, stop and report; do not rewrite chunks by hand.

## 3 Unchanged

Operator preparation continues as already authorised. Phase B still waits for a separate release file.

```claims
X01 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_MTR_TRIAL_AND_THROUGHPUT_142_r2.md | e4fa4cf97569948cdc61ce4a2b6d5194bba1f395f0828f5daad9eb269d7360d8
X02 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_STEP1_SSH_PERMISSION.md | d8fd4f77fbc100894cd84c3b4d80a48862d1383d04372e5485e86d04d86090ec
X03 | exec | T5\cl471_wayformer_training\remote\xfer_batch.sh | 6981049fed6fb8007f30616c539ccb8e0b3df0cd1dd2f814d4e65ff4ce867bb4
X04 | line | T5\cl471_wayformer_training\remote\xfer_batch.sh | 2 | contains "resumable, chunked, compressed stream of batch 0001 from 243"
X05 | line | T5\cl471_wayformer_training\remote\xfer_batch.sh | 29 | contains "nice -n 19 ionice -c2 -n7 dd if=$SRC/0.h5"
X06 | line | T5\cl471_wayformer_training\remote\xfer_batch.sh | 3 | contains "Ledger of finished chunks = resume point"
X07 | line | T5\cl471_wayformer_training\remote\xfer_batch.sh | 16 | contains "DST=/tmp3/thsxw_wf/data/$PRODUCT"
X08 | line | T5\cl471_wayformer_training\remote\xfer_batch.sh | 30 | contains "dd of=$DST/0.h5 bs=$BS seek=$((i*PER)) conv=notrunc status=none"
```
