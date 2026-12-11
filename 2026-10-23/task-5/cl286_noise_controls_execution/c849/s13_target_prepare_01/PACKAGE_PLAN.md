# S13 package generation and independent offline comparison

Builder SHA-256 `3793647953b2db218141825f884e7312f4e6e82360fe5cf3dbc585688fa28dcc`. Checker SHA-256 `2a32e9e7fc53dcac4c87e47d04d5ee34c23b014b4d20417c14389e60b3cd7dd4`. Run builder then checker once after the coordinator pins the actual harness inputs. Each writes new files exclusively and prints its result. Preserve stdout, stderr and each interpreter exit separately. An unexpected result ends dependent operations.

| Property | Source and positive case | Required negative |
|---|---|---|
| Archive identity | Independent checker reopens the actual tar and compares its complete set and every digest with PACKAGE_MEMBERS. It also checks TARGET_CONFIG, members file and tar digests in the identity table. | Alter one candidate byte with the original member pin retained. Require outer member digest rejection. |
| Original-to-case identity | For each S12 mode, map each dependency from the saved S7 prepared config to the area-specific S7 dependency bytes or candidate bytes. Compare original documents, candidate executables, S7 archived copies, scope tracer and checker individually. | One changed immutable byte violates its original digest. |
| Regenerated bindings | Each proposed mode has its own target root. Check actual config paths, native manifests, deploy tar, freeze, supplied fixture binding, transfer and PREPARED entries. | Change one binding file while recomputing its outer member hash. Require the inner binding predicate to reject. |
| Fresh attempt | Restrict each case to its approved input set. An absent destination passes the local path guard. | Existing destination must reject. Insert a stale ownership record with a correctly recomputed outer member pin. Require rejection for an unexpected case member. |

The target suite retains the six S12 mode names and original ordering. The builder materializes bytes only beneath S13 and never calls the target interpreter. The separate staging area holds the external entry, configuration, ordinary-file tar manifest and authority. Only a separately authorized target execution could establish which source the target actually loads and how the kernel terminates a process.
