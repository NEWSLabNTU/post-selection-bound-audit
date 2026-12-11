# CL660 consultation packet: accepting MTR training when a custom CUDA attention operator sits on the gradient path

Tier 1 - If this packet is incomplete or slanted, the acceptance rule for MTR training is set on a wrong basis and several days of training are wasted; recovered by the pre-launch check before MTR training starts.
Action: none
Written {{NOW}} by the reviewer session of the project. Recipients: two independent reviewers, one reached through an API call and one through the project owner. Inputs: this file alone; the excerpts F01 to F18 in section 6 were read from the named files by the script [C01] and stored as [C02]. Write target: none, the answer goes in the body of your reply. Downstream: the project owner rules on how MTR training is accepted. Possible spend: one model call per reviewer.

## 0 How to answer

Answer the five questions of section 5 in the body of your reply. Do not write files and do not call tools. For every statement say what it rests on: an excerpt (give its F number), general knowledge of PyTorch or CUDA (name the version you assume), or conjecture. Close with a list of facts you needed and did not find in this packet.

## 1 The study and where MTR enters

The paper sentence this serves: "Under a fixed budget the hindsight gain from choosing which surrounding agents a predictor sees is unreliable, and the mechanism behind it (the sign of a gain is set by the projection of the output shift on the error direction; the gain of one replacement is close to additive) holds on five models, two of which do not come from the UniTraj code base."

- Every model is trained by us from scratch with three seeds. Each model works on a fixed roster: the ego vehicle is the prediction target and the K nearest surrounding agents fill the model's slots. Three kinds of action act on the roster (delete one agent, replace one by an agent outside the roster, permute the order), and each action is one more forward pass. The main metric is the top-1 ADE of the ego over +0.1 s to +3.0 s at 10 Hz (F12).
- AutoBot, Wayformer and MTR are to be trained on both nuPlan and WOMD; DenseTNT and NDPNet on WOMD first (F13b).
- MTR is taken from the UniTraj implementation at the commit our AutoBot training loads. The 32 files under its models/mtr directory are byte-identical to those of the public repository of the paper "Beyond Accuracy" (Park et al., NeurIPS 2026) (F18). The MTR configuration in our commit sets 40 epochs (F04); Table 2 of that paper also lists 40 epochs for MTR (the table is not excerpted here).
- The owner proposes 40 epochs per seed on a server with A100 cards (F13).
- All readings on a model are taken from forward passes of one stored checkpoint in evaluation mode: the baseline and every action variant. For Wayformer the registered checkpoint is the final epoch (F03). The same is intended for MTR; nothing is registered for MTR yet.

## 2 The reproducibility rule now in force, and what bit-level comparison has been used for

- The owner's ruling of 2026-10-30 for the training entry (F01, original Chinese). In English: strict deterministic mode is adopted and registered as an explicit deviation; where a deterministic algorithm is not supported the run raises an error and stops; it may not be downgraded to a warning, and nobody may register an exception by themselves and continue; the actual hardware and software versions, precision, random sources, loader and sampler settings and process-level environment variables are bound; the switches are not a guarantee across environments.
- How our training entry enforces it for AutoBot (F02).
- The requirement as we state it to executors: two independent launches of the same configuration give bit-identical checkpoints (F12). The Wayformer plan carries the same test on stand-in labels before the real fit (F03).
- This rule is enforced in the AutoBot training entry (F02) and written into the Wayformer plan (F03). A training entry for MTR has not been written.
- What a bit-level comparison of checkpoints has been used for so far (F10): in the exposure-retraining experiment on AutoBot, one arm was retrained after a change to the entry that adds recording of the initial parameters, and each of its 100 per-epoch checkpoints was compared bit for bit with the earlier run of the same arm; one metadata path was declared in advance as allowed to differ [C03]; no development-set score of either arm was computed before all 100 comparisons had passed.
- Whether MTR will get an exposure-retraining arm of its own is undecided (F14).

## 3 Code facts about MTR (read from the code; nothing was run by us)

- The encoder and part of the decoder use local attention through a compiled CUDA extension, version v2 by default (F05, F04).
- Forward kernels: the weight kernel writes one output element per thread (F06); the value kernel sums over the local neighbours in loop order inside one thread and writes one element (F07).
- Backward kernels: both add gradients with atomicAdd into buffers that several threads write (F06, F07). In the weight kernel grad_key_features is indexed by key, and one key can be a neighbour of several queries; in the value kernel grad_value_features is indexed by the value token in the same way.
- The extension is built by the repository's setup script. It is not a PyTorch built-in operator.
- Other operators on the MTR path found by a keyword scan (F17): boolean-mask reads and boolean-mask writes of feature tensors, topk, sort, argsort, max pooling over points, BatchNorm1d in the polyline encoders, dropout 0.1 in attention and feed-forward layers, and a second compiled extension for k-nearest-neighbour search that supplies the neighbour indices. Which of these raise an error and which stay silent under strict deterministic mode on the target PyTorch build has not been checked.
- PyTorch on the server that trained AutoBot is 2.11.0+cu128 (F09). The version on the server proposed for MTR has not been read.
- The upstream training script is shown in F08 for reference; our own entry replaces it. Under distributed strategies the sample order has to be established from the bound Lightning version (F11).

## 4 What has not been measured

- We have not run any MTR training step, forward or backward.
- Whether two independent launches give different checkpoints, and how large a difference would be, is unknown.
- Whether repeated evaluation forwards of one checkpoint agree bit for bit is unknown.
- An earlier code survey concluded that MTR training cannot reach bit-identical checkpoints with the present operator. That conclusion is an inference from the kernels in F06 and F07.

## 5 Questions

1. If two independent MTR trainings do not give bit-identical checkpoints, which sentences of the paper or which checks lose their protection, and which are unaffected?
2. Given the facts above, which checkable conditions would be sufficient as a replacement for "bit-identical checkpoints"? What is missing?
3. Is there an implementation that makes the backward pass deterministic without changing the forward values? What are its costs and risks?
4. Which other operators on the MTR path raise an error or are silently non-deterministic under strict deterministic mode? How can this be established before training?
5. What should be measured before training, and how, so that this matter is settled before any evaluation label is read?

## 6 Excerpts (machine-generated by [C01]; "L" is the line number in the named file)
