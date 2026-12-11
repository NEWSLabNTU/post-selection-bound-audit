# Push 26 (2026-11-18, UTC+08:00): three supplements issued after executors stopped

All times are local (UTC+08:00) on 2026-11-18.

- `cl254_training_split_bias/PROMPT_CL254_SUPPLEMENT_01.md`: issued at about 01:52 after the executor found that the training data were no longer on the server named in specification v1.1. It changes only where the training-split part is computed. The file itself was written to disk at about 10:20; its body is the text given to the executor at 01:53.
- `cl254_training_split_bias/PROMPT_CL254_SUPPLEMENT_02.md`: issued at about 10:15 and approved at 10:19. It changes the tolerance of an engineering check (agreement of forward passes across machines and batch compositions) from 1e-5 m to 1e-3 m with identical Top-1, which is the tolerance the frozen registration amendment (section A4) assigns to changes of batch composition. This change was made after the result of that check had been seen (identical Top-1 on 200/200 records, maximum difference 2.29e-5 m). At that time no forward pass on the training split had been run and no development-set ground truth had been read for this task. No definition, endpoint or reading was changed.
- `cl250_womd_eval_ledger_forward/PROMPT_CL250_SUPPLEMENT_03.md`: written at about 10:20. It resumes the label-free forward passes of the WOMD-trained predictors after a wait limit expired; the ledger format stays as locked. No future ground truth of the WOMD evaluation shards has been used.

`HASHES_OF_FILES_NOT_INCLUDED.txt` lists the executors' stop reports and the CL250 report, which are not included.

At the time of this push, the status of CL253 (dispatched at about 01:35) is not known to the reviewer and none of its results has been viewed; no result of CL254 exists.
