# CL829 existing PC receipt loop adaptation

Tier 2 - An unattended PC receipt loop must remain restricted to the already released first seed and existing receiver.
Action: none

Owner confirmation requested solely because the owner previously instructed that no new monitor be added. The a0003 failure demonstrated that server-side startup does not run the PC receiver. The current agent is receiving manually while this preference is pending [N01].

The concrete proposal reuses the existing first-seed PC receipt loop with 241/WOMD paths and the unchanged formal receiver. The source difference changes wrapper/receiver bindings, control/runner paths and transport timing. One read-only connection waits up to five minutes for a request; a transport error waits five minutes before reconnecting. The existing receiver remains responsible for exact request binding, capacity admission, transfer, per-tensor verification and acknowledgement [C01][C02][C03][C04].

The prepared loop serves seed 20261006's existing a0004 continuation, then exits at its terminal state. It does not launch training, modify scientific parameters, or restart a failed receiver/training job. The process would run on the PC with its console hidden, writing logs beside these proposal files. It has not been started [C02][C03][N01].

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\records\nuplan_142_formal06_launch_review\receipt_service.py | 7f3b0c53864deac40188a10d08ccb4aa4cae888d52945d9c4fca67db281bbefe
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\receipt_recovery_20261205\pc_receipt_proposal\receipt_service.py | bcc82f2d925ecaa94e71e562505dd397b66415228fe5b817810fb0e174d222f2
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\receipt_recovery_20261205\pc_receipt_proposal\poll_a0004.sh | 2cac35826cb8c74ea5cc51b3d2d48710410d69cafed174962e67ae071ad3043b
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\pc_archive_one_241_formal.py | 49ec0863ca23cf3382cf4f6dc8b9f7b5cad61a60c07eada5c86c34c523d2904c
N01 | nocode | Pending owner preference and process-launch status; this file does not authorize a new monitoring process.
```
