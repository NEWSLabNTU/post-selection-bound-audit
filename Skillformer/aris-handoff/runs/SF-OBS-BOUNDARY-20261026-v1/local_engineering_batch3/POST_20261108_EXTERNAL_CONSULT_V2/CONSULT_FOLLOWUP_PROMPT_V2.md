# Follow-up to your round-2 review: section 5 only

Your previous answer to the round-2 request reached the output-token limit. It ended at the start of section 5 ("其他遗漏或需要纠正的问题"), after the sentence beginning "所附 `SceneModel.loss()` 对两个主臂使用完全相同的 `SmoothL1(beta=1, reduction="mean")`；raw reshape 为".

That truncated answer is attached at the end as `PREVIOUS_RESPONSE`, together with the original request (`CONSULT_PROMPT_V2.md`) and the same evidence files. Sections 1–4 are complete; do not repeat them.

Please write **section 5 only**. Its subject is anything else that is wrong in the attached evidence or code that the author has missed. Examples:

- a bug in the loss or target scaling of the raw head;
- a data issue in specific records;
- the interaction between AdamW eps 1e-4, the weight-decay magnitude you referred to ("当前衰减量本来极小，见第 5 节"), the AdamW update and norm-5 clipping;
- the OneCycle β1 cycling;
- the state encoder dropout 0.5;
- the RoadGraph post-norm layer;
- the logging and instrumentation gaps that would block diagnosis.

Apply the same rules as before:

- Be adversarial.
- Verify claims against the attached files.
- Mark every claim as 【核验】, 【核验·汇总】 or 【判断】.
- Say plainly when something is correct, and do not manufacture findings.
- Stay within the original scope limits.

If something here changes a recommendation you made in sections 1–4, say so explicitly.

Answer in Chinese.
