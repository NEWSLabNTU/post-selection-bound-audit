Only the authorized source/metadata readback was executed. SSH exited 0; 38 files (29 source files), 575556 bytes. All source pre/post stat fields were stable; all received file SHA matched; eight comparison-plan UniTraj source hashes matched. No scientific package imported, no data/weight opened, no V1-V8 or comparison executed.

Installed metadata: Python 3.10.22; pytorch-lightning 2.6.6; torch 2.11.0+cu128. Independent lightning and lightning_fabric dist-info were not found in the exact site-packages; this does not mean the lightning_fabric package is absent. Its move_data_to_device implementation was fetched.

unitraj/train.py and three YAML files are repository templates, not frozen training settings. The template passes train_set.collate_fn to both DataLoaders, calls Trainer.fit, uses accelerator cpu/debug or gpu/nondebug and strategy auto/debug or ddp/nondebug. No explicit precision argument is in this template. Installed Trainer defaults precision=None; actual connector selection is not collected.

Retrieved training and evaluation loops call convert_input, _on_before_batch_transfer, then strategy.batch_to_device before step dispatch. Retrieved Strategy calls the LightningModule transfer handler, which calls transfer_batch_to_device then on_after_batch_transfer. Retrieved BaseModel training_step/validation_step directly call self.forward(batch). Source excerpts, including conditional branches, are in EXCERPTS.md with exact line numbers and hashes. This is source evidence, not a statement of input equivalence or execution approval.

AST direct-definition inventory found no named transfer/precision hooks in the 11 fetched project Python files. This is limited to listed files and direct definitions; imported factories, monkey patches, configuration overrides and full environment behavior are not proved absent.

Remaining concrete references are listed in MISSING_ITEMS.json, particularly the inherited Fabric precision base and Trainer connector selection. No additional SSH or retry was performed to fill these gaps.

unshare --version: util-linux 2.37.2. dpkg: util-linux 2.37.2-4ubuntu3.6. No installed C source or signal test was obtained. Readback commands/stdout/stderr and original files are retained.
