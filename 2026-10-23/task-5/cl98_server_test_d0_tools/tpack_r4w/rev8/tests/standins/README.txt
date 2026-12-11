STAND-INS, test use only.  None of these packages is Lightning, OmegaConf, h5py, MetaDrive, ScenarioNet or UniTraj.
They exist so the entry's control flow can be walked on this machine, which has none of those packages installed.
A pass here says nothing about the real H5 read, the real Lightning version or a GPU.
The one real file these tests load is the production-bound base_dataset.py (c190bd89...), read-only, through the stubs.
