# F_decision: map, placement, acceptance, and section 6

CODE = `D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/code`
MINE = `C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/final_read/decision`

**State.** The code is written and tested on made-up data only, in MINE. CODE is unchanged (`diff -r` empty). No server, network, real label or reading was touched. The first read is not approved, and nothing here starts it.

## 1. What each quantity is

| | definition | file:line |
|---|---|---|
| Predicted residual r̂ | (30,2) in m: ridge prediction of the residual left after C-eval. Fold a's test windows use the model that excludes fold a. Array `BASEB[alpha][a]`, n x 30 x 2, 0 where not replaceable | fit29/cl298_core.py:190-204 (test windows: 204); residual 169-172; ridge cl244_core.py:59-81 |
| Speed layer | P10: deciles of v0 on the training windows of the exclusion set | cl298_core.py:167; cl243_core.py:19-26, 43-61 |
| Axis v | first right singular vector of the layer's residuals, not centred; sign so that the sum of x is >= 0; scaled to a mean frame length of 1 (no unit) | cl259_core.py:84-99 (sign 95, scale 97) |
| **N6 projection, signed** | `np.einsum('mtc,mtc->m', rhat, V)`: sum over 30 frames, in **m**; not mm, not divided by 30. In memory: `fields('N6',a,alpha)['ip']`, over the replaceable windows only (`r_idx`, `pos_r`) | cl259_core.py:114-116; cl298_core.py:311-329 (328) |
| Gate | score = abs(ip), NaN where the axis is missing or ip == 0; acts where score > tau. The sign is already lost in `n6[a]['sc']` | cl259_core.py:119-130; cl298_core.py:342-343, 367-377; cl248_core.py:47-51 |
| Threshold | `tau` of the fold, same unit as the projection, can be +inf or -inf. Already stored in F_statistics `choices['N6|F0'][a]['chosen']` | cl298_core.py:372; cl245_core.py:42-53; staged_r10.py:190 |
| **Residual length, N6 fit** | `gate_score(r̂)` = 1000 x mean over frames of the length, **mm**, at N6's alpha | cl248_core.py:42-44 |
| **Residual length, S fit** | the same at S's alpha. `lam` is not multiplied in; it goes into the header | cl298_core.py:274-298 (S choice 288-296) |
| Fold | sha256("womd-fold-v1\|"+id) mod 5 | fit29/features.py:23-25 |

**Where they do not exist**
- Under abstention of N6 or S, all three do exist.
- For a window without an input to replace (L = 0, which includes every window with fewer than 31 neighbours, native.py:30-37, 135) none exists.
- The projection alone is also undefined where the layer has no training window or the product is exactly 0.
- A seed whose gate failed never reaches the fit (native.py:133), so it has none.

**Not stored anywhere today.** F_projection (projection39.py:181-222) is registration supplement S7 Part A: projection and sign of S0 and of every deletion on the true S0 error, as summaries. It has no per-window value and nothing of N6.

## 2. How the values are taken

- The port is `_debug` of `score_ext`: signature cl298_core.py:142-143, text 148-149, filled 437-438. It passes references; the only other effect is that `del fcache` (440) is skipped until the function returns.
- `native.fit_seed` does not pass it (native.py:144-146), and native.py must not change.
- So `decision41.watched(box)` puts a function in front of `cl298_core.score_ext` for the time of `three.one` and removes it in `finally`. The lookup is `lib.c298.score_ext` at call time (main.py:11), so no file of fit29 changes and no random number is drawn.
- `take()` runs the moment `score_ext` returns. It reads the cached fields and requires abs(projection) to equal the gate's own score **bit for bit**.
- A fault in `take()` is kept as one word (no traceback, so no references). The fit returns what it returns without the port. A fault of the fit itself passes through as before.
- `second()` works the three columns out once more from X, E and the chosen alphas: own layers, medians and axis, and the ridge by singular values instead of the normal equations. It is stored beside the values, as `main`/`second` are in F_product.

**Memory**
- BASEB is 67 MB at 5,858 windows. The six-arm cache is at most about 0.4 GB by formula; both are already held at that moment today.
- `take()` + `second()` on random numbers of full size: 0.6 s, 13 MB peak, 1.2 MB stays, record 0.36 MB.
- With the garbage collector off, none of the 26 references I tracked is alive when the next step begins, also after a fault in `take()`.

## 3. Where the record is written

- `staged_r10.py`, after `store(out,private,THREE)` (line 432) and before line 433 and C: `keep(out,private,'F_decision',...)`. Two tries, then only `out.unrecorded` names it.
- It is **not** in `unfinished()` (222-228), nor in `due` of seed41.py:342. A missing record therefore never holds the seed.
- `finish()` (300-303) tries again only when it is called for something else.
- `store41.py:26` needs the name; `begin_exclusive` (227-228) refuses unknown names.
- `restore()` (328-372) opens a fixed list (331, 346, 360), so the joint step never asks for it. `beside()` line 527 filters `unrecorded` by 'projection', 'profile', 'endpoint'; 'F_decision' contains none, so even a failure leaves no trace in a member.
- `check_extra40.contents()` (119-140) refuses any list over 5 entries or any window name.
- **Header:** source, index, gate, order_sha256, folds (alpha, p, tau of N6; alpha, lam of S), text of units. **Arrays:** projection, residual_N6, residual_S, second (n x 3), replaceable, defined. Gate failed: header only.

## 4. Acceptance (`check_records40.py`)

- **Absent:** one HELD line, same exit code. First line and last line (`F ACCEPTED, C accepted`) keep their form.
- **Present and wrong:** REFUSED, exit 1.
- **Checks:**
  - gate, window order, masks against the F journal, folds equal to F_statistics;
  - `abs(projection) > tau` exactly where F_acted says N6 acted, and the same for N6-1se with its own tau;
  - a non-zero value in every window with an axis, acted or not (a gain is 0 where N6 abstained);
  - not in the order of any arm's gain (only in folds with 12 or more such windows);
  - N6 and S lengths bit-equal where both chose one alpha;
  - N1, N2, CG act exactly where the length is above their threshold, when they chose that alpha;
  - `second` within `eps`.
- **Limit, stated plainly.** If the projection alone is replaced by a gain, every version I tried was refused. If `second` is faked the same way:
  - a flipped or removed sign cannot be seen from the sealed files;
  - on 25 windows, numbers built to fit every flag also pass; on 170 windows both such fakes were refused.
  - What protects there is the bit-for-bit comparison before writing, and code review.

## 5. Tests run (made-up data, all in MINE)

| what | result |
|---|---|
| Seeds 06, 07, 08, a refused 06 (25 windows) and one 170-window seed, old program against new | all 10 (refused seed: 7) other records byte-identical; receipts, read counts and acceptance lines the same |
| Fakes and damaged records, `check_two.py` | 46, 46, 46, 9 and 44 checks, 0 failed |
| Write fault once, twice; fault in `take`, in `second`; fault of the fit | named only, nothing waits, other records identical; the fit's fault still ends the stage |
| `finish()`, real `store41` sink, disk full for this record | 5 and 6 checks, 0 failed |
| Joint step with the record, without it, and with a failed one | same eight members; a member carrying the column is refused; 16 checks, 0 failed |
| Whole entry `parent41.py`, old and new program on the same made-up ledgers | 30 receipts identical, F_decision added; 7 members identical, exit record differs only in `at_ns` |
| Entry with the record failing in 06 and at first try in 07; entry where 06 then dies | 37 checks, 0 failed; no person asked |
| `second()` against the registered functions, 5,858 random windows, nearly dependent features | at most 4e-12 mm and 2e-13 in the projection; tolerance is 1e-7 |

Two things about my own tests:
- My first test (`check_one.py`) failed one check per seed because I expected a both-columns fake to be refused on 25 windows. I corrected the expectation, not the acceptance (`check_two.py`). I also removed an early return in `decision()` so that every reason is named.
- The entry rehearsals ran longer than a minute, in the background, one at a time.

Not tested: the changed line in `seed41.close`, for a record whose log line is lost.

**Other places that name the records and need the line**
- rehearsal/run41.py:96 and 214.
- first_read_fields/run_joint40.py: its fixed sets.
- first_read_fields/run_acted40.py:40: its lambda overrides `_debug`, so F_decision would come out as `NotTaken_KeyError` there.
- `direct41.py` compares all files and needs nothing.
- If you rename the versions: staged_r10 is imported at check_extra40.py:35, common41.py:177, joint41.py:16, prelabel41.py:22, seed41.py:37. check_records40 is named at check_extra40.py:31, prelabel41.py:58, seed41.py:92 and in the text of release41.py:55.

**With item 1 of the dispatch (recompute after a C error):** the same input gives the same F_decision bytes (run twice). Compare it only where it was sealed both times.

## 6. Supplement section 6: does it suffice?

**Yes, once F_decision exists. Today the projection is the one thing missing.**

| needed | where | order |
|---|---|---|
| Window order | `sid` of the rows of journal F (staged_r10.py:116-117); equals INPUT.json order (ledger41.py:139-141); digest `order_sha256` in F_acted (staged_r10.py:204) and F_decision | the reference |
| W4, W2 | F_product arrays, mm (staged_r10.py:182) | same |
| Acted flags | F_acted `N6|F0`, `S|F0`, `replaceable` (staged_r10.py:207) | same |
| Projection | F_decision only | same |
| Ego speed, frame 20 | in no record; label-free input: `s0_obj_trajs[0,20,35:37]` of each window's npz under `inputs.npz_root`, digests in INPUT.json (ledger41.py:165-176; formula 266) | joined by window id |

- Shown on the 170-window made-up seed: both three-way splits came out of the records plus the histories. The speed counts equal those F_profile stored in the read (`top1_30_p0/p1/p2`).
- Speed cuts 0.5 and 5 m/s are cl240_core.py:18, 34-36, the same as the held-out registration line 232 that the NOTE cites.
- Tertile cuts of abs(projection): take them on the windows with `defined` = 1. That is the NOTE's "N6 可出手窗" (line 38).
- N6's action rate by abs(projection) rises by construction, because the gate is on that number. Say so beside the table.
- A seed whose gate failed has no W4, W2, flags or projection. If F_decision is missing for a seed, only the projection split falls away.

**Files read outside the access block:** two single passages cited by the NOTE itself (contract r3 lines 38-52, held-out registration lines 228-236).