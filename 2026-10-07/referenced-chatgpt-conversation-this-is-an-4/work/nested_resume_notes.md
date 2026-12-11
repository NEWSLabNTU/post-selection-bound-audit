# Current authorized task (do not stop at a progress report)

User explicitly requested strict nested inner-validation early stopping for SF/WF and approved rebuilding outer folds3/4 parent frontends plus symmetrically rerunningfixed100/1000 controls. CPU-only confirmed and actual CPU probepassed. Must persist to actual results.

Workspace outputs/nested_early_stopping. Plan.json locked. Bootstrap imports original selector, original motionV2 recipe, CPU torch2.7.1 fromwork/torch271. Frozeninputs work/objective_snapshot. New assets work/nested_assets (8MB GTtraining tensors+observations+VAE+stats+parentweights). No rawnuPlan needed. No GPU required. Motionworkers1thread; selector4threads.

Audit found old innerCV training feature donors would have seen currentinner-val. Fix30 new40-scene donors(two20group exclusions, reusedbidirectionally), plus10 parent60/80 donors for folds3/4. OriginalV2 fold3/4 feature caches existed butactualdonor/checkpoints/meta absent andno knownmodelreproducedfuture descriptors. User approved rebuild preservingoldcache and redoingmatchedcontrols. Originalfolds0..2all300scenesreplayed againstfrozen15donors withinGPU/CPU2e-4tolerance; auditpassed.

Running tool sessions: motionworker0=22122, worker1=80548; worker2=30651 completed exit0. Latestprogress37/40completed. Orchestrator latestsession40273 iswaitingfor40, thenautomaticallyfeatures.py→3selectorworkers→choose.py→3refitworkers→report.py→audit.py→write_report.py. DoNOT duplicate pipeline or restart oncechildworkersstarted. Sourceorchestrate latest includesaudit/report(updated/restartedbefore40complete).

Eachinner selector runs1000continuousupdates5checkpoints, 60train20val matchingoriginalinner groups,120trajectories. Stepchoice perbackbone×outerfold (10), mean U80scenes after3seedavg, tiesearly. Nooutertestlabelsused untilallchoices/refitsdone. Trimmed/worst-tail diagnostic only. Scratchrefit80 all3seeds30trajectories withsamecache forselected/fixed100/fixed1000; continuous1000 savesvariants atpreselectedsteps, observationaloutertestonlyscoresnoGTuntilindepreport. Folds0..2weights expectedbitwiseold100/1000, folds3/4repairedbaselinechangedanddisclosed.

All programs syntaxchecked butactualpipelinehasnotyetcompleted; don'tclaimresults. Needmonitorphase.json, pipeline.log, selector_worker.py_[0/1/2].log, refit_worker.py_[0/1/2].log. Any worker failureorchestratorraises; fixonlynecessarybugs, preserveexistingcommits. Commit contracts dependplan notsource, soavoidtrainingsemanticchangesnow.

Features.py currently waits all40 andthenmakes3600NPZ:3200inner +400repairedouter. Needchecknative inputmetadata keys(original_SF_tokens,native_tokens) passedsmallreconstructiontest, shared120andfullsameoldproxy recon exact.

Audit.py finalexpected1800decisions30refits×3variants×20,3600featureproofs,10choices. Report.py outputs6mainrows, pairedCIvs100/1000, perseed/fold/scene. Write_report.py currentlytable/designdescription; needsactualresearchinterpretationafterresults includingWFextsceneinfluenceandbroadenedimprovement. Add metriccontrolsnewnotoldlegacytable. Package_results.py runafterfinalaudit/manualinterpretation toZIPallnewassets/state/featurecache/proofs. Stageorchestrate doesn’tauto package yet (manualafterreport).

Browserlocalpreviewwasdeniedinprior task; don’tretryorworkaround. NoUIvisualQAneededthisroundtablesonly. Keepuserupdated<=60swhenworking; don’taskmorepermission unnecessarily. DeliverconciseChinese finalwithactualtable,stepchoices/report/archivelinks. ResearchisexploratoryexistingVal100,notfreshindependentvalidation. Don'tclaimuniversalrelevance.
