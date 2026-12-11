# CL722 one-shard build environment correction

The first request on 241 stopped while importing `MetaDriveType`, before any scenario or HDF5 was opened. The original receipt is 0164. The prior CL211 production launcher on the same host and interpreter obtains MetaDrive and ScenarioNet from its two existing repository paths through `PYTHONPATH`. The revised request supplies the identical process-local import path and runs the same bound MTR build code and configuration. The existing task-local source and first failure remain in place.
