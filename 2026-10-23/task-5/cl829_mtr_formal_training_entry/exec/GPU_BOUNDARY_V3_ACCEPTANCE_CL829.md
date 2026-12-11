# CL829 GPU boundary v3 acceptance plan

Tier 1 - A false result can allow a device mutation or reject correctly owned IPC. Keep the initial findings and independently check the new revision.
Action: none

This plan covers local synthetic traces and the exact rendered candidate. Target validation is a separate action under the ruling [C01][N01].

| Property | Actual check | Positive and single-field negative cases |
|---|---|---|
| IPC object provenance survives name removal | The auditor records the creation event, live names, namespace links and per-process descriptors. A deleted annotation needs a proved descriptor and generation. Clone copies or shares the known table according to its flags. A new open, close, range close or exec invalidates affected provenance [C02][C03][N01]. | Exclusive open, unlink, then shared mapping from the same descriptor passes. Change just the descriptor, generation or source path and refuse. Exercise descriptor duplication, close, alias and fork inheritance [C01][C03][N01]. |
| Device node operation scope | Device I/O is classified separately from successful metadata or allocation mutations. Failed attempts remain in the output. Driver ioctl policy still needs evidence review [C02][C03][N01]. | A registered driver request reaches evidence review. Change to successful fchmod, fchown, ftruncate, fsetxattr, fremovexattr or fallocate and refuse. A denied fchmod remains visible [C01][C03][N01]. |
| Same scientific input and actual candidate binding | Re-render from checked v2 bytes and verify that exactly the trace selector changes in the child argument list [C04]. Run fixtures on the packaged v3 source and verify the manifest [C02][C03][C04][N01]. | The preserved 21 v2 cases retain their outcomes. Both original v2 classifications reproduce before checking their corrected v3 outcomes [C01][C03][N01]. |

Evidence is scoped to observed trace events. When inheritance has not been observed or provenance is lost at exec, the auditor requires a new proved open. The target smoke remains responsible for real trace coverage, process and exit closure, mount behavior, and device evidence [C01][C02][N01]. A name and the object it denoted can have different lifetimes. See [Linux shm_open/shm_unlink](https://man7.org/linux/man-pages/man3/shm_open.3.html), [mmap](https://man7.org/linux/man-pages/man2/mmap.2.html), and [clone](https://man7.org/linux/man-pages/man2/clone.2.html).

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v2\RULING_CL829_CPU_ACCEPT_GPU_V2_REVISE.md | fc4c117f8596e1dd3c98fe36ccaf9be78dbab0605474190d31e299f9c7fdbf1a
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\audit_gpu_boundary_v3.py | 860a31dc0ec3f958296e7f5accb434c1c062c208acd6de08bab59b978afc3ede
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\check_gpu_boundary_v3_local.py | 847fecf057a8287e938baa34aa4e339cd26b8fee5ea0569c7dd8b5e738dc32e2
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\prepare_gpu_boundary_v3.py | dd543328666f77743b7d7d20250564bf2bcfd103705217f297bed830adcde8b9
N01 | nocode | Planned validation inputs, cases, scope and evidence limitations
```
