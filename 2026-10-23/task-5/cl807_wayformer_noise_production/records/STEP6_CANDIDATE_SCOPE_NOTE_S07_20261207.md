# CL807 seed 07, dispatch 46d78c38 section 6: seed-06 values the dispatch does not list as allowed differences

Written 2026-12-07 ~06:05 by CL462 接续, before deriving any step-6 code. No candidate, binding or release has been written, and nothing has been sent to 142 for step 6.

**Where 07 stands.** The CPU gate, merge, S5 and the GPU chain all passed:
- S5: 20/20, #2230.
- GPU chain: zero, rehearsal and access phases all exited 0 at 05:48:50 (#2231 start; final reading #2256, CL807_S07_GPU_CHAIN_STATUS_15_RAW.txt).
- The eight R/V/B10/RANK receipts all have status `pass` (#2257, CL807_S07_GPU_RECEIPTS_RAW.txt).

## What section 6 item 1 allows

The candidate is a seed-07 revision of `run_cl807_production_nas_r4.py` (a0df1c7c…), "with the MIG memory admission and continuation that seed 06 needed to finish". The allowed differences are:
- the seed check (line 15);
- the `record_only` check (line 19);
- the source root (line 11);
- the training-control binding.

Seed 06's NAS input binding is to be reused "if its module and binding carry nothing seed-specific".

## Seed-06 values outside that list (read on the PC from the files named; digests checked)

### A. `code/run_cl807_production_nas_r4.py` (a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c)

| Line | Text | Why it cannot stay for seed 07 |
| --- | --- | --- |
| 12–13 | `WAVE_SHA = '46b3ad57…'`, `MANIFEST_SHA = 'cf19c196…'` | These belong to the seed-06 source. The 07 gate root has WAVE 8d718771… and manifest 1ce1ee30…. They might count under "source root" (line 11), but the dispatch names only line 11. |
| 65 | `import run_cl807_r2 as base` | run_cl807_r2's Run refuses a seed-07 WAVE (`SEED = 20261006`; line 84 refuses any other seed). The 07 gate root's seed-bound entry is `run_cl807_s07.py` (ee117286…). The candidate would have to import that, or run_cl807_r2's checks fail on the 07 root. |
| 122 | `event('CL807_PRODUCTION_PLAN', dict(seed=20261006, …))` | A seed value in the printed plan event. Left as is, a seed-07 plan would print seed 20261006. |
| 132 | `event('CL807_PRODUCTION_ENTRY', dict(…, seed=20261006))` | The same in the entry event. |

### B. MIG memory admission and continuation

- **`code/cl807_mig_memory_admission_v5.py`** (a860b81a…). No seed value. GUARD_SHA dcb15f83… is gpu_rehearsal_r4.py, which is the same member in the 07 bundle (kept byte-identical). The MIG and parent UUIDs are unchanged, so it can be reused unchanged.
- **`code/run_cl807_resume_memory_v5.py`** (951e6420…). This is the seed-06 continuation wrapper:
  - line 19 requires `seed 20261006` and `status 'owner_authorized'`;
  - line 37 requires the attempt folder under `/tmp3/thsxw_wf/cl807/s06_resume_memory_v5`;
  - line 39 fixes the source `r4_scopefix_a03`.

  Section 6 asks for the candidate "with" the admission and continuation, but it does not say whether that means:
  - (i) a seed-07 copy of this wrapper (seed, attempt folder and source changed), with its own continuation JSON; or
  - (ii) installing the admission inside the candidate entry.

  Either way it is new seed-07 code beyond lines 11/15/19.

### C. NAS input: `code/cl807_nas_input_r1.py` (e3cf1d70…) is seed-specific

- line 7: `PREP = /tmp3/thsxw_wf/cl807/s06_nas_input_prep` (checked at lines 36 and 42);
- line 38: `doc['seed'] != 20261006` refuses any other seed.

So under section 6 the binding cannot be reused as it is. A seed-07 module revision (seed and PREP folder) and a new seed-07 binding plus copy receipt would be needed. Line 60 (`wave['seed'] == base.SEED`) follows `base`, so it adapts once `base` is run_cl807_s07. The content identity (SOURCE receive path, INDEX 7f5ba0c4…, 2915 windows) is the same for all seeds.

### D. Training control: `code/cl807_mtr_record_r4.py` (4ad6e045…) is seed-specific too, not only its binding

- line 15: `SOURCE = r4_scopefix_a03`; line 16: GUARD is read from the seed-06 root;
- line 35: the binding must sit in `…/s06_production_r4`;
- line 39: `cl807_seed != 20261006` refuses seed 07.

A new binding alone would be refused. A seed-07 module revision is needed as well. MTR run cl829-mtr-nuplan-s20261006-a0002 was still running at 05:52 (no run_end_record), so the binding would go to that run.

## Ruling asked

Section 6 lists four allowed differences. For seed 07, A–D need further ones: the source pins, the `base` module, two event seed values, the continuation form, and seed-07 revisions of the NAS input and MTR control modules. These touch the seed binding, which the owner's standing rule reserves.

So I stop before deriving, and ask for one of:
1. **Derive with all of A–D disclosed.** Staging only in s07_production_prep_r1, with nothing run beyond template-check/plan.
   - Each file is derived from its seed-06 source by counted replacements.
   - An AST diff shows only the listed changes.
   - The NAS module and binding stay byte-for-byte seed 06's apart from seed and folder.
   - Continuation form (ii) or (i) as the owner picks.
2. **Wait for a supplement** that lists the allowed differences.
