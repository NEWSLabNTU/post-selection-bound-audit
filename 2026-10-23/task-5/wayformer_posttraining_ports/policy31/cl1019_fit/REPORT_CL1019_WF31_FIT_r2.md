# CL1019 | Wayformer nuPlan WF31 fit delivery

Tier 3 - the approved development accesses have occurred; this report records their terminal outcome.
Action: read-only

241 GPU1 completed the registered own, additive and loso_mean fits serially. The detached fit exited with code 0 and no first error. The terminal collection queried existing fit records [C01][C05][C06][C09]. Report r2 revises this scope sentence on line 6; the first gate receipt has been retained [N01].

## Preflight and launch

- Read-only preflight 6913: the four bound files matched; output roots were absent. Available memory was 108,704,192 kB and disk availability was 1,941,770,104,832 bytes [C03].
- Deployment 6914: authority, unlock and reservation snapshot matched. The tmux waiter PID was 3628090. It observed MTR WOMD 08 completed at 40 epochs, then submitted detached actual fit PID 3628132. The runtime check recorded 47 entries and the approved snapshot matched [C04][C05].

## Mode timeline (Taipei, UTC+08:00)

| Mode | Start | First table open | Mode PASS |
|---|---|---|---|
| own | 2026-12-12T13:33:34.950+08:00 | 2026-12-12T13:33:55.349+08:00 | 2026-12-12T19:21:18.973+08:00 |
| additive | 2026-12-12T19:21:19.057+08:00 | 2026-12-12T19:22:34.211+08:00 | 2026-12-12T23:38:48.049+08:00 |
| loso_mean | 2026-12-12T23:38:48.130+08:00 | 2026-12-12T23:39:06.422+08:00 | 2026-12-13T03:20:13.007+08:00 |

The fit comparison receipt records identical bytes for the six shared G_direct action and selection files, between own and each variant. All three modes record Delta 2.4881979157507845 mm. Exact server receipts: records/EXIT.json and records/FIT_COMPARISON_RECEIPT.json [C05][C06][C07].

DRAFT_ACCESS_CLOSEOUT_88_90_CL1019.json is for coordinator review; no entries were appended to the PC access log. No held-out scoring, confirmation access or follow-on operation is part of this delivery [C01][C08][N01].

```claims
C01 | sha | T5\cl1019_wf31_fit_release\RELEASE_CL1019_WF31_FIT.md | 1c72b81becf1f97bd61b895df44f904ecb52125d08e7f5f60790926d208df267
C02 | sha | T5\cl1019_wf31_fit_release\CLAIMS_RELEASE_CL1019_WF31_FIT_2.txt | b0256c9a4db2886252b15b9be055fbb491a28e8d9fd78b25f1a147df387ffd89
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1019_fit\records\SSH_6913_stdout.txt | 4c13887e6a43898fcd432c4b99acfe46fd38a195c346238dc7fd793251cac219
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1019_fit\records\SSH_6914_stdout.txt | c85bf1f11cbd24b2a14d02c7be9471cbffeb2a4e111ddddd90568f80d59aa313
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1019_fit\records\SSH_7287_stdout.txt | 855c2a8798bb3c9a086d7270c865514864d0d8c228c751b0a0c0abeee5cd6907
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1019_fit\records\EXIT.json | 4b70c6fe24163c857c692a909d1f4740b1850935750f06a858939b8e43d16759
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1019_fit\records\FIT_COMPARISON_RECEIPT.json | 49084c2bf64cbdc5f856e2a308b0df23c65c0d4be2895927037073850afa562d
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1019_fit\DRAFT_ACCESS_CLOSEOUT_88_90_CL1019.json | e283b9a8adc99cb39881a743cb657b7f111ae365c8a4421033d9d136af49ba5e
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1019_fit\read_status_cl1019.sh | a85f7f5864283673e0f9f3b2cefa79907e4d03feaef074183988e8a3e94e62cc
N01 | nocode | Recorded scope of this terminal collection.
```
