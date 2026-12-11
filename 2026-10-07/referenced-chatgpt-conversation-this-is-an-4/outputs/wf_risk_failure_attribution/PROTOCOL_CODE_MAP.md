# Protocol-to-code mapping

|Requirement|Implementation / evidence|
|---|---|
|Frozen features,MLP,loss,B,labels,folds,seeds|Original source contract+REGISTRATION.json; C input archive byte manifest; SOURCE_MANIFEST.json / integrity.json|
|A same init/batch/seed/update; change weights only|audit.py A, 450 matched checkpoints,15 controlled gradients; original uniform R0 reduction parity|
|Largest weight difference trace|A.json traces: label-independent max difference,loss contribution,unclipped/clipped gradient,AdamW update,checkpoint logits,locked threshold|
|A distinguishes changed logits from final decisions|A.json decisions_equal and parameter/logit comparisons; all original WF primary risk rules are `all`|
|B cached continuous50/100/250/500/1000|audit.py B, B_events.csv and B_curves.csv; no new training|
|Actual risk stopping criterion|B.json nested60 original BCE-selected steps exactly replayed; U fixed-logit0 veto diagnostic only|
|Cross-fitted training Top1|Original R1 weight_provenance; policy train/step-selection excludes target; identical diagnostic policies across arms|
|C four spaces, own model|representations: original184D,learned LN184,32D SiLU,logit; original constant fallback explicit|
|C two reference distributions|All legal swaps vs frozen independently cross-fitted executed B Top1; scene-balanced group-kNN k10|
|C scene/recording/seed/duplicate isolation|One fixed seed/model per context; record map; excluded query recordings; exact184D duplicate removal; original100 are100 distinct recordings|
|C percentile baseline|Noncat Top1 anchors leave own recording out; label-independent SHA drop matches reference cardinality; neighbor full D/token list retained|
|C provenance and interpretation limits|Case kind, train seen flag, proxy policy sizes, positive-support counts; no OOD/representation proof claim|
|E mean/trimmed/tail/cat/ratiometric metrics|audit.py E / local_E.py; seed-averaged original100 scene utilities; both cat denominators and unique scene rate|
|Outer-test no choices|No fitting,checkpoint replacement,threshold fitting,normalizer fitting; known outer labels for case diagnosis only|
|D/F boundary|STATUS.json D pendingGPU; original confirmation metadata sealed; no raw-label acquisition in this phase|

Learning curve plots are descriptive across repeated model observations, scene-equal over3 dangerous training scenes; they are not confidence intervals or independent positive counts.
