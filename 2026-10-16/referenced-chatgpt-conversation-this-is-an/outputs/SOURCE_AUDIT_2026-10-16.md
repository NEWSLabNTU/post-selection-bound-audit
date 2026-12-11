# External source audit

Access date: 2026-10-16 (Asia/Shanghai). Excerpts below are concise field/claim notes rather than copied pages.

| Source | Type | Key supporting field or excerpt |
|---|---|---|
| https://argoverse.github.io/user-guide/tasks/motion_forecasting.html | Official documentation | 250,000 scenarios; 11 seconds; fields include scenario ID and timestamps in ns. |
| https://argoverse.github.io/user-guide/getting_started.html | Official documentation | Public anonymous S3 prefix for AV2 Motion Forecasting. |
| https://github.com/argoverse/av2-api | Official repository | Motion Forecasting schema and serialization implementation. Local installed code shows optional `slice_id` and timestamp reconstruction. |
| https://github.com/argoverse/av2-api/blob/main/NOTICE | Official license notice | Data/docs CC BY-NC-SA 4.0; API code MIT. |
| https://www.nuplan.org/ | Official project page | Approximate hours/cities; account/terms-based dataset access. |
| https://github.com/motional/nuplan-devkit/blob/master/docs/dataset_setup.md | Official repository documentation | Dataset hierarchy, archive/account agreement, v1.1 and map setup. |
| https://github.com/motional/nuplan-devkit/blob/master/docs/installation.md | Official repository documentation | Tested Python 3.9 environment. |
| https://waymo.com/open/data/motion/ | Official documentation | 103,354 20-second segments, 10 Hz, 70/15/15 split, 9-second windows. |
| https://waymo.com/open/data/motion/tfexample/ | Official schema documentation | Unique scenario ID and timestamp fields in TFExample representation. |
| https://waymo.com/open/terms/ | Official terms | Access/license terms and non-commercial restrictions. |
| https://github.com/waymo-research/waymo-open-dataset/releases | Official releases | TensorFlow-version-specific Waymo packages. |
| https://github.com/google-research/causal-agents | Official research repository | Validation-based perturbation labels, login/license requirement, TFRecord/proto format. |
| https://github.com/vita-epfl/UniTraj | Official repository | Requirements and MTR CUDA extension definitions. |
| https://github.com/metadriverse/ScenarioNet | Official repository | Python range and conversion extras for nuPlan and Waymo/TensorFlow. |
| https://github.com/metadriverse/metadrive | Official repository | MetaDrive source and package requirements. |
| https://argoverse.s3.amazonaws.com/?list-type=2&prefix=datasets%2Fav2%2Fmotion-forecasting%2F | Official public object metadata | Anonymous paginated object names and byte sizes; exact split totals saved in the S3 inventory artifact. |
| https://argoverse.s3.amazonaws.com/datasets/av2/motion-forecasting/val/00010486-9a07-48ae-b493-cf4545855937/scenario_00010486-9a07-48ae-b493-cf4545855937.parquet | Approved official sample | 158,651-byte val parquet; SHA256 verified before reading. Used only for columns, `slice_id`, and start/end timestamp inspection. |

Saved local/server evidence includes repository commit hashes, package lists, CPU import output, PyTorch compile metadata, anonymous S3 inventory, approved sample source headers/record, restricted parquet inspection output, and SHA256 manifests. Authentication-only pages or object listings were not accessed.
