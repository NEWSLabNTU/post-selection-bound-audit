# CL739 Supplement 12 acceptance plan

All references below are relative to this dispatch delivery. The unchanged embedded suite and inputs are bound by the final2 tar and V1_3_FINAL2_FILE_SHA.txt. No real gains or labels.

| Property and governing source | Positive case | Negative control and expected observation |
|---|---|---|
| Timeout under chain launch, §1.1, tools/test_s12_faults.py + tools/s12_fault.py | Both fault markers reached in the actual isolated watchdog with the synthetic sigblock injection. At 2 s limit plus the registered 30 s margin, final2 exits by SIGKILL for OSError and 65 s stall. | Change only the implementation to final. The same group survives the deadline in each case and the test harness cleans up its own process session. |
| Individual atomic publication, §1.2, same two scripts | A killed writer leaves its target absent. Driver.finish returns engineering_failure for interruption inside DONE and complete for interruption inside MANIFEST after valid DONE. | Change only to final. Mid-write kill exposes a single opening brace at the public path. A truncated DONE raises a driver parse error. |
| Normal identity, §1.3, remote/run_s12_final2.sh and tools/check_s12_identity.py | 30 prior tests OK including P34F, two syn_noise runs, all r2 bytes including both metadata files equal, only added readings file, all values equal to s11_final for same policy. | The exact-equality checks reject one modified byte or reading value. P34F separately mutates one reading field. |
| Package and unsigned record scope, §1.4 and §2.3, tools/check_s12_scope.py | Two allowed files differ, 49 members match staged files and digest list. All unaffected freeze sections equal. | Third-file mutation or one trailing character in the freeze record fails scope. |

Preflight is read-only on 241. Require all recorded prerequisites, absent output paths, then checked hashes, space and synthetic targets before starting. Preserve raw SSH request, output and exit state. A disconnect is not a successful preflight.

Attempt 2 implements a 15-second bound on publication. All scientific expectations, test cases and checks are identical. Remote namespace s12_final2b. See the first attempt reason and raw outputs in the parent delivery.

## SHA-256 before acceptance execution

ee3ec073dafae679cd69c99c3f6b0d34c7c92f88f1ecee5ab6c546b234c4efdf  tools/check_s12_scope.py
583ddbc57a7f7b556f96e9330448f2f28d87ce17a5e044f2084eed7b4fe3bd04  tools/check_s12_identity.py
e0afeb35b92fd7485b9ccc997764f33bb0da1f2868d5e186360cf19bf5c431ec  tools/s12_fault.py
20c6452e8794c78fc11751aafe2817b22b099746b7d412cc75d583a06272578d  tools/test_s12_faults.py
4db5c641d9024e05741edec75a0d91a021668d46fa35f8a4a106d5f43e000b5e  remote/s12_preflight.sh
195bf42f0f5f47574e92a334141e34fb3f38285aac69296c5092bcc12bedac97  remote/run_s12_final2b.sh
e1ce4ebe32bd9217dd4254346025675faf25333e050cd1ab272ed103dc16c036  remote/deploy_s12_final2b.sh
c92c75b2f401d5f36b15a0c3648552920e2730abbbe9e017ddf36ab1ba7b2acd  tools/test_cl739_supp11_p34.py
dcf95d52ec99a89d4f3ffafe4d68bb1acceada548d1503ec7d811e8c911d4509  tools/session_s12_inventory.py
4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a  V1_3_PACKAGE_CL739_final2.tar
