# CL722 trial binding revision 2 reason

Receipt 0057 uploaded all bound candidate files, then the task-local finalizer treated the formal Wayformer configuration's field wrappers as their values. Receipt 0058 reports the actual configuration schema. Every used field is an object containing `value`. The local formal configuration generator creates that same wrapper around every field.

Revision 2 unwraps those launch-bound values in both the finalizer and the R5 trial driver. All provenance, digest, device, data-scope and resource comparisons remain. The new launcher names the new driver. The first scripts and both receipts are retained. The receiver plan is still created exclusively after all bindings pass.
