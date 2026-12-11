# NDPNet / DenseTNT WOMD — preparation r5 review and command erratum

Tier 1 - An incorrect actor changes the intervention. A broken entry costs a seed handoff. The accepted input bytes, joined predictions and target Bash diagnostic distinguish the two.
Action: none

**Disposition.** Accept A and the shared action, native forward and ledger portions of B. Reject the literal two Bash invocations printed in r5. The invocation below corrects that defect for the later run owner. This review authorizes no compute reservation, formal inference or truth access. The release basis is research-core, CL635 discipline v4 and CL801 commit gate v5. [C01][C02][C07][C12][N01]

## Independent readback

- The supplied r5 digest matches. All 17 file bindings and all 16 evidence file hashes and sizes match. I compared the 118 per-window proof with the registered CL250 rows and the retained cache sequence. All 5,858 unique windows preserve the SDC, raw20 anchor, ordered baseline and outside slice. I also joined the per-payload hashes and map/track counts. The target reader checked physical pose and history fields as it decoded the payloads. The lab-drive destination receipt records 2,661,324,800 bytes and the same original archive digest. [C01][C03][C04][C05][C09][C13][C14]
- Both discrepant sorts involve invalid raw20 actors with a 1e10 key in the target proof and public row. Window c9584e07f386939f differs in 37 positions and 609d0b30575dab2c in 42. All are outside the baseline. The registered table fixes the actor for each replacement. There are 3,247 windows with replacements and 2,611 without, with 96,660 outside IDs in total. [C02][C04][C05][C13]
- I opened the four SQLite files and reconstructed each action directly from the full table. Both models agree on the physical identities of all five paired actions. The four ordinary actions used r3 and a sample index. The affected replacement used r4 and the full index. At raw20, SDC 3242, R:1:194 removed 302 and appended 3213. Each of the ten stored rows has the expected roster, six finite 60-step xy paths, six finite scores, and the index of the largest native score [C03][C05][C06]. All are rehearsal-weight outputs. Source-access accounting in partial r2 documents two raw builds. The tie continuation used the history archive. The available scope record covers retained project artifacts and disclosed commands. [C01][C02][C03][C04][C05][C06][C08][C10]

## Corrected invocation for a later per-seed run

The shell file deployed on 118 has CRLF on all 19 lines. Its SHA matches r5. On 118 the original file failed Bash syntax parsing at line 10, exit 2. The tie rehearsal invoked Python directly. Filtering the line endings in a stream preserves every other byte and passes the target Bash syntax check for both model names. The on-disk r4 file retains its original bytes. [C01][C07][C08][C09]

In Bash on 118, choose the completed seed, its model and assigned device. The example variables illustrate one invocation. The device and time of formal execution belong to the later run. [C06][C07][C11][C12][N01]

```bash
W=/home/thsxw/ndpnet_densetnt_evalprep_20261203/run_ledger_recovery_r4.sh
MODEL=ndpnet       # or densetnt
SEED=20261006      # or 20261007
DEVICE=cpu         # use the device assigned to this inference run
set -o pipefail
sed 's/\r$//' "$W" | bash -s -- "$MODEL" "$SEED" "$DEVICE"
```

## Next work

1. Each seed proceeds on its own completion receipt and final checkpoint identity. NDPNet uses epoch32.ckpt at completed epoch 32. DenseTNT publishes last.pt each epoch and requires the completed epoch 30. The preceding training release reserves each card for its second seed. Use suitable separate capacity or the card released after its serial training commitment. The existing plan credits any already completed final-weight example for that exact entry. [C06][C11][C12]
2. Per model and seed the table yields 5,858 baseline, 148,468 deletion, 2,996,460 replacement and 148,468 order-control predictions. The total is 3,299,254. Keep the output on the project lab drive. The previous SQLite estimate is approximately 40.54 GB per seed. Derive runtime from actual production progress and report peak memory per training seed from its completed run. [C05][C10][C11][N01]
3. While training finishes, the scientific work is to specify each model's application of the existing WOMD comparisons, including which features use native score magnitudes. Score the SDC's native Top-1 over raw21–50 when the applicable analysis permits. Report hindsight improvement separately from gains realized by a decision-time rule; retain the windows without outside candidates in the full denominator and show the replacement-eligible denominator. Interpret effects per model and seed in light of the raw80 training-population difference from the preceding three models. [C11][C12]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\DELIVERY_WOMD_NATIVE_INPUTS_SHARED_ACTIONS_COMPLETE_r5.md | a6a7e9d1ede1890a8900fed7a9a053f5a69b9188296ff061c1de7a35b834f931
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\RULING_REGISTERED_TIE_ORDER_118.md | bb571ebf988651c867b8af671f9fbf2d2c9fae065f2ab7d531bbf369c129846d
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\final_evidence_r4\manifest.json | cd3c2614dcdd8c6f4ff17ae7d2930d3611a09878b75177640d6bfda9b85d59f3
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\final_evidence_r4\native\readback_118_r3.jsonl | d485b19eb35ef62adaa69936c88547332b680a3fb1f839b60aa3df7b8df6ac64
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\final_evidence_r4\native\windows.jsonl | 7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\REVIEW_R5_118_BASH_READBACK.txt | c489cf36f473c6ecb68004d468fbaad5a802539d0c40c5342a802ed8d5f0008c
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\tie_rehearsal_118.sh | d0f465faebb1cabfb72b3384870b7f7417292afd017cb9d71e68acbc8faba507
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\records\finish_recovery_118_r4.txt | a49e3dfe7726b5e5253a1a2f7486ca47d1b35e8c44f5d2eb65b47c21f147a544
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\DELIVERY_WOMD_NATIVE_INPUTS_SHARED_ACTIONS_PARTIAL_r2.md | de597e546530107443df5c1e13b88bff22bc8d7bd5caaed8a25649be4b74407f
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\POST_CHECKPOINT_PLAN_WOMD_20261203.md | 65f76845caff08029ea43f45e3925f99b8f33604c379ba07f8cbbadcde1c49bb
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\DISPATCH_WOMD_NATIVE_INPUTS_AND_SHARED_ACTIONS_r2.md | 883e0fd2bc42f69150699f81d73669cdca3c9c997b7f0c7277219515e2c71080
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\indexes\stage0\windows.jsonl | 968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac
C14 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\indexes\cache\WINDOWS.jsonl | cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f
N01 | nocode | Coordinator's disposition, future scheduling and research interpretation. The review used a read-only target syntax check and preserved the original experimental artifacts.
```
