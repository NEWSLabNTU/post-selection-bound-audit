# Push 28 (2026-11-18, UTC+08:00): CL259 specification v1.1

All times are local (UTC+08:00) on 2026-11-18.

- Push 27 (commit a50643bd4900239c33b95c4d967d9ac9f5d7737d, 10:43:26) recorded specification v1.0 of CL259 with four one-forward comparators (N1-N4).
- An external-opinion round on the CL253 results asked two outside models, without showing them the CL259 design, to name the fairest one-forward comparator. Their answers were read at about 10:53.
- Specification v1.1, written at about 10:55, adds the two comparators they proposed (N5, N6) and three controls on selection (another window's swap menu, another window's prediction, a random subset of 58 swaps). The condition for concluding that the gain needs the window's own swap forward passes is tightened from four endpoints to seven. `AMENDMENT_01_CL259.md` lists every change. The definitions and grids of N1-N4 and of the three extension arms are unchanged, and the v1.0 predictions are kept verbatim next to the new ones.
- At the time of this push CL259 has not been sent to an executor, no code for it exists, and none of its quantities has been computed. The cross-family review of v1.1 (`cl260_*`) had not been run; if it leads to changes, a further revision will be pushed before any ground-truth read.

`HASHES_OF_FILES_NOT_INCLUDED.txt` lists the two external responses.
