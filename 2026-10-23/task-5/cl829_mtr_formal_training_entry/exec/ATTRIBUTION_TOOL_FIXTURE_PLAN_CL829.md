# CL829 P12 checker fixtures

This is a CPU tooling check, using float64 synthetic tensors and no dataset or native CUDA operator. It establishes the attribution checker's positive and negative behavior; real S2 on each authorized card remains separate.

Run the saved `attribute_native_backward.py` through `check_attribution_fixture.py`, five repeated backwards with the required mock microbatch metadata of 64. The fixture supplies two custom autograd classes with the same node names and saved-input attribute shape used by the native wrappers. Their deliberately changing backward returns should be attributed to that node with identical incoming and saved-forward input digests. A single class-name change to `OutsideComputation` must be refused. A constant backward must be refused because it exposes no divergence to attribute. Expected node names and repetition/batch requirements come from CL829 P12 and the saved checker interface. No tolerance or real-model acceptance result is set from this fixture.

Record this plan and both source digests before the first invocation. Execute on 118 using its bound Python, with CUDA hidden and all output retained under this task's records directory.
