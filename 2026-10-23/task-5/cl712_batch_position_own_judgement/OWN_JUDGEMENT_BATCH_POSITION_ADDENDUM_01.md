# Addendum 01 to my own judgement (written after reading gate R of the noise-control code freeze record, before the packet is sent and before any answer)

Not for the packet reviewer or the answerers. The first file is unchanged.

What I had not read when I wrote the first file: the zero-amplitude check on the final checkpoints (1,647,996 rows per seed with original-input content at many batch positions and sizes) found a largest trajectory difference of 0.349 mm, zero Top-1 changes, and in the 30-frame Top-1 mean a largest per-window value of 0.017 to 0.027 mm; the experiments on six windows found rows of one batch bit-identical to each other and the output determined by the number of rows in the batch.

Changed design:
1. First establish on variant content what the six-window experiments show for original-input content: an action's output depends on the number of rows of its batch and not on its position or on the other rows. Few windows, minutes.
2. If that holds, "direction by position" is not a property the deviation can have; what remains is a difference between batch sizes, which in the formal ledger separates the rows of partial last batches (the last slots and candidates) from the rows of full batches.
3. Size on all actions: per action the 30-frame mean Top-1 distance between the formal ledger and a single-action ledger; if its maximum is as small as on original-input rows (below 0.03 mm), every gain is fixed to within twice that, and the only readings left open are windows whose stored winner gap is below that bound.
4. My guess of a line is unchanged in form (a fraction of the winner gap) but I now expect the measured size to be about twenty times below the median gap.

Changed probabilities: maximum 30-frame mean Top-1 distance over all actions of one seed below 0.05 mm: 0.75; some position class with resultant-length ratio above 0.2 after controlling for batch size: 0.10; at least one answerer concludes from the excerpts that position cannot matter and only batch size can: 0.65.
written 2026-11-28 14:19:33 +0800
