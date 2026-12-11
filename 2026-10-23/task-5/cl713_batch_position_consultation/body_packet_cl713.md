# Consultation packet: when does a batching-dependent numerical deviation count as directional, and what follows

Tier 1 - if this packet leans or lacks facts, the answers cannot be used and one consultation round is lost; recovered by rewriting under a new file name.
Action: none
Written at {{NOW}} by the reviewing session of the project. Recipients: two independent answerers. Inputs: the files in section 7. Write target: none. Downstream: the owner fixes how the check is read and what follows from it. Possible spend: one model call per answerer.

## 0 What we ask of you

Answer the seven questions in section 6, in English, in about 1,200 words in total. For each judgement say whether it rests on an excerpt of this packet (give its tag), on general numerical or statistical knowledge, or on conjecture. Do not write code or files beyond your answer. We state no preferred design in this packet. If you think the packet leans toward an answer or omits a fact you need, say so in question 7. Excerpts are verbatim lines of the project's documents and code; most are in Chinese. Sentences without a tag are our own description.

## 1 The study in brief

A trajectory predictor for the ego vehicle is frozen. Its input holds 14 surrounding agents. An action deletes one in-context agent or replaces one by an agent outside the context. For every window a label-free ledger stores the complete model output of the original input and of every action [@nomix]. Later, with the realised future, each output gets a loss J (Top-1 average displacement error over 3 s, in mm) and each action a gain against the original input of the same window [@dj]. Three training seeds of the predictor are called systems. The development set has 2,915 windows on 40 vehicle-days. A held-out set is registered to be read once.

## 2 How the ledger batches the forwards

- Order of one window's rows: the original input, then one deletion per occupied slot, then all replacements with the slot as the outer loop and the candidate as the inner loop [@act0][@actdel][@actrep].
- The rows are cut into batches from the start at a fixed batch size; batches never mix windows [@chunk][@nomix]. The batch size is a command-line parameter and is bound into the ledger header [@cli][@hdr].
- What follows from this (our description): the row index of an action is a fixed function of its type, its slot, its candidate index and the number of candidates of the window; its position inside a batch is that index modulo the batch size. The original input is always the first row of the first batch. The other rows of a batch are variants of the same window. The last batch of a window is usually not full.
- The formal development ledgers of the three systems used batch size 128 (our description). Counts for the development set at that batch size: [@cn14].

## 3 What is registered and what was measured about batching

- Evaluation numerics and the two registered tolerances: [@evalcfg][@t5][@flip]; the registered reading and the registered statement about within-window noise: [@read][@noise]; the measurement these rest on: [@reason].
- That measurement in the report: [@hdr3]; rows of its table: [@permrow][@fliprow]; the reasoning given for the tolerance: [@tolrow]. Ledger throughput reported there: [@thr].
- The signed plan of the second model carries the same two lines: [@tier]. Development quantities quoted in the same plan: [@gap].
- Noise controls. Two registered zero-amplitude checks: [@zr][@zv]. Result of the second at the code freeze: [@vdesc][@vsum]. So repeating the formal batching reproduces the formal ledger bit for bit; the deviation discussed here is fixed by the batching and is not a run-to-run random quantity.
- The first zero-amplitude check was run on the final checkpoints of the three systems over all windows that have candidates: [@rcov][@rhow]; result: [@rall][@rread]. Its batches hold copies of the original input in the batch shapes of the noise-control production, so the compared rows have the content of the original input and sit at many batch positions in batches of many sizes (our description).
- The cause of those differences was examined before the freeze: [@rconc]. Experiments on six windows: [@e0][@e1][@e2][@e3][@e4]; scale: [@ulp]. Over all windows: [@w680][@tail80][@one97][@multi][@top0][@same15].
- A label-free quantity defined in the same record, per window the largest 30-frame mean distance between a zero-amplitude Top-1 trajectory and the formal original-input Top-1 trajectory: [@t1ddef]; values: [@t1d06][@t1d07][@t1d08].
- Not measured (our description of the record as far as we have read it): rows with variant content compared across packings; the formal ledger's own later and partial batches compared with any other packing.

## 4 Readings the deviation could reach

- Every gain of a window is taken against the same original-input output [@dj]. A deviation on the original-input row therefore shifts all gains of the window by the same amount; deviations on variant rows can differ from row to row (our description).
- Sizes: the largest single-coordinate differences measured are at the 0.1 mm scale [@fliprow][@rall]; in the 30-frame mean of the Top-1 trajectory the measured values are in [@t1d06][@t1d07][@t1d08]; the median gap between the best and the second-best action is quoted in [@gap]; the same excerpt quotes deletion gains of tens of mm.
- Registered cross-seed readings: [@b3d][@b3o]; values known for them: [@xseed].
- A hypothesis raised inside the project, untested: because batch position is tied to slot and candidate index, a deviation with a stable direction by position could favour the same actions across windows and systems and so raise cross-seed agreement readings.

## 5 Decided conditions and open points

- Owner's ruling of 28 November: [@r3]. Not ruled: [@rnot].
- The held-out ledger has not been generated; its batching is bound at the approval step called 7b: [@ho27][@ho1121][@ho11][@ho99].
- For later models the owner has ruled (our description): the changed-batch check uses the two lines of [@tier]; if it fails, the remedy is to forward one action per batch, and the tolerance is not relaxed. For the third model the choice between one action per batch and batched forwards is open and waits for a measured throughput.
- The check has to be label-free. The development labels of the first model have been read and scored for the registered analyses; scored tables are stored. No held-out data may be read.
- The ledger tool can produce a further development ledger at another batch size, including 1, without a code change; every shard stores each action's output with its identity, so two ledgers can be compared action by action (our description from [@cli][@hdr][@nomix]). Its throughput at one action per batch has not been measured.
- A numeric line chosen for this check needs a derivation that can be written into the registration.
- Not decided: the quantity, the grouping, the statistic, the null, the lines, which packings are forwarded, on how many windows and systems, and what follows from each outcome. These are what this packet asks.

## 6 Questions

1. Under the formal batching the batch position of an action is a function of its identity. What should "the deviation has a direction" mean operationally: which quantity (an output displacement vector, a scalar derived from it, Top-1 changes), grouped by what (position, batch number, action type, slot, system), and measured against which reference output?
2. Which forwards are needed to separate an effect of position from an effect of action content, and to tell either from noise? Is one reference packing enough, and which packings would you forward; all windows or a subset; one system or three?
3. Which statistic and which null would you use, with which resampling unit, given 40 vehicle-days and up to several thousand actions per window?
4. By which derivation should a deviation be counted as large enough to matter for (a) which action is best in a window, (b) readings near zero, (c) cross-seed agreement readings? Which reference quantities would you use, and which of them need labels or stored scored results?
5. For each outcome you can foresee, what follows for the batching of the held-out ledger to be bound at 7b, for the evaluation batching of later models, and for the development readings already made on a ledger that is not redone? What may the paper write, and what may it not write?
6. If the held-out ledger and the ledgers of later models were forwarded one action per batch, what would this check still have to establish, and for which readings?
7. Which facts did you need and not find here? Does any wording or selection in this packet lean toward a design?

## 7 Sources (digests in the claims block)

@@SOURCES@@

## 8 Excerpts (verbatim lines; the line number of each is in the claims block; a bracketed tag repeated inside an excerpt was inserted by the assembling script and is not source text)

@@EXCERPTS@@
