# CL829 minimal S1 on the first real WOMD microbatch

Tier 1 - A numerical comparison on one bound training microbatch. Failures retain the actual input and outputs.
Action: none

Use the existing s2_bound.json configuration and the existing 241 archive_entry_r2 loader and initial model construction. Seed 20261006, first 64 frozen samples, train mode, 32-true, accumulation scaling 1/4 and strict settings are inherited. Perform one model forward and one native backward with no optimizer step.

For each actual attention call, compare the same native forward function under the reference autograd wrapper on the same input tensors. Compare the native backward outputs and the existing reference_backward outputs once against independent CPU FP64 slot enumeration. For each element compute the actual structural n including zero products and duplicate references, Y=sum(a*b) and S64=sum(abs(a*b)). Enforce zero output when n=0 or S64=0, otherwise abs(output-Y) <= 2*gamma_n*S64+8*n*2^-126, with gamma_n=n*2^-24/(1-n*2^-24). All inputs, upstream gradients, outputs and FP64 quantities must be finite.

Record encoder/decoder labels and actual shapes, sample identities/order, initial model tensor digests, per-gradient maximum budget utilization with element position and n/S64/error, forward bit equality, code/config digests, runtime and GPU peaks. Stream and release the per-call comparison. A failed numerical comparison writes its actual tensors and stops.

Reuse records/attention_double_positive.txt and records/attention_double_negative.txt. The latter single-index violation already gives four failed comparisons. Do not rerun either case or the earlier A/B, S2, S3, S5 and timing work. No added tests, batches or checkpoints.

The invocation inherits the prior 1200-second single-microbatch acceptance budget. The S1 supplement governs the comparison and introduces no additional budget or timing gate.
