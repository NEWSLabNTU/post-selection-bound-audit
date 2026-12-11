# Packet, round 18: which label-free checks are enough before a perturbation experiment is run

This packet is self-contained. It does not say which checks the authors lean towards. Nothing described here has been run.

## 1. Setting

- A frozen trajectory predictor takes a batch of inputs. One input row holds the ego vehicle in slot 0 and up to 14 surrounding objects in slots 1 to 14, each with 21 history frames; per object there are a trajectory array (position x, y in columns 0:2 plus velocity, heading, size, type and time columns), a validity mask per frame, and two auxiliary position arrays that the predictor does not read. A map is shared by all rows of a window.
- A "ledger" already exists for every evaluation window: the unmodified input (S0) and every legal single-object deletion and swap were run through the predictor and the outputs stored. In the ledger, a window's actions are run in batches of a fixed size B (128); S0 is row 0 of the first batch; the last batch is shorter.
- The predictor is run in evaluation mode with deterministic settings. An earlier registered test of this pipeline found: the same input in the same batch position reproduces bit for bit; the same input in a different batch composition or position agrees to within 1e-3 m in all trajectory outputs with the same top-scored mode (observed differences were of order 1e-5 m).

## 2. The experiment

Three perturbation controls will be run on three trained models and 2,915 windows (2,455 of them have L ≥ 1 candidate objects; a window with L candidates has 14 × L legal swaps; 1,647,996 swaps in total).

- N1: per window 14 × L draws. Draw q picks one surrounding object and adds one planar vector of length δ (random direction from a registered generator) to the x, y of all its valid history frames, and to the two auxiliary position arrays. Nothing else changes. Each draw is one forward row.
- N1b: per window 14 × L draws. Each draw shifts all 14 surrounding objects, each by its own vector of length δ.
- N2: every surrounding object and every candidate object is shifted once by ε; then the complete ledger of the window (S0, deletions, swaps) is recomputed on the shifted inputs with the ledger's own batching.
- δ ∈ {0.1, 0.3, 1.0, 3.0} m; ε ∈ {0.01, 0.1} m. Random directions come from a generator seeded per (experiment, amplitude index, window index); the order of draws is fixed in writing.
- Ground truth must not be read until all code is frozen. So every check of the code before the freeze has to be label-free: it may use inputs, the stored ledger outputs and new forward passes, but no truth.

## 3. The problem

The registration contains one sentence about a label-free check: "at amplitude 0, every draw of N1 and N1b is run with the same batch shape, row position and storage precision as S0 in the ledger, and its prediction must equal the ledger's S0 bit for bit; N2 at amplitude 0 is run with the ledger's batching and every action must equal the ledger's action of the same key bit for bit."

Taken literally, the N1/N1b part needs one forward batch per draw (the draw in row 0, 127 companion rows): about 1.65 million batches per model and method, the cost of more than a hundred full ledgers each. That is not feasible. The sentence has to be replaced before anything is run. The replacement must be decided now, without results.

For the real (non-zero) runs, draws of N1 and N1b can be packed consecutively into batches of B rows per window; that costs one ledger-sized pass per model, method and amplitude.

## 4. Candidate components (order arbitrary; any subset may be chosen, and others may be proposed)

- P: at amplitude 0, for every draw, compare the constructed input arrays with the cached S0 arrays byte for byte (no forward pass).
- Q: at amplitude 0, run the packed production batching for the first batch of every window that has candidates, and compare each row's prediction with the ledger's S0 under the 1e-3 m / same-top-mode tolerance.
- R: as Q but for all batches of all windows (one ledger-sized pass per model).
- S: at amplitude 0, for a fixed subset of windows, run draws singly in S0's batch shape and row position and require bitwise equality with the ledger's S0.
- T: at a non-zero amplitude, for every draw, compare the constructed arrays with the cached S0 arrays: the difference must equal the drawn vector on exactly the intended entries (x, y of valid frames of the intended objects, and the auxiliary arrays) and be zero everywhere else (no forward pass).
- U: at a non-zero amplitude, recompute the drawn vectors independently from the written definition of the generator and draw order, and compare them with those the production code used.
- V: for N2 at amplitude 0, recompute the complete ledger with the ledger's batching and require bitwise equality for every action (one ledger-sized pass per model).
- W: for N2 at amplitude 0, do V only for a fixed subset of windows, and for all windows compare the constructed input arrays of every action byte for byte with those of the ledger (the ledger stores a digest of every action's input tensor).
- X: an invariance check with a known answer, for example shifting every object and the ego and the map by the same vector, if the predictor's inputs are such that the output must then be unchanged up to the same vector.

## 5. Questions

1. What can go wrong in such an experiment that a label-free check could catch? List the distinct failure modes (not more than eight), most damaging first, and for each say whether it would bias the reported gain upward, downward or unpredictably.
2. Which set of components (from section 4 or your own) is the smallest that covers every failure mode in your list? For each failure mode name the component that catches it.
3. For N1 and N1b at amplitude 0, is a prediction comparison needed at all once P holds for every draw? If yes, what does it catch that P cannot, and is the first batch per window (Q) enough or is the full pass (R) or the single-row bitwise subset (S) required?
4. For N2, is V required, or does W give the same assurance?
5. Which tolerance should a prediction comparison under different batch composition use: the registered 1e-3 m with the same top mode, something tighter based on the observed 1e-5 m, or bitwise? State what a failure at your chosen tolerance would mean.
6. Is there a failure mode that none of the label-free checks can catch and that only shows after truth is read? If so, name it and say what should be written down in advance about it.
