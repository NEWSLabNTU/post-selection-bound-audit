# v1.1 checkpoint round-trip repair

Observed on the discarded v1 smoke: checkpoint/native parameter tensors and config were exactly equal. Each path was repeatable. Trainable-eval versus frozen-eval predictions differed by 1.9073486328125e-6; both frozen paths and latents were bitwise equal. Disabling only MHA fastpath did not remove the difference; no particular kernel is identified as the sole cause.

v1.1 compares both sides in frozen eval + inference_mode and restores all original trainability and per-module mode flags in finally. It also requires exact state tensor equality. The absolute prediction tolerance remains 1e-6. No training data, split, model architecture, frozen VAE/z, seed, optimizer, schedule, precision, update budget or checkpoint selection setting changed.

Use a new package and workspace. Preserve v1 package/workspace/logs/checkpoint and read-only audit. Prepare a fresh signed v1.1 contract from the same verified inputs, then rerun all smoke gates. No old smoke state initializes production training. This is a harness repair within the same controlled scientific protocol, not a change justified by confirmation outcomes.
