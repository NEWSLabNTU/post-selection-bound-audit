# P06 independent software origins [C01][C03]
Tier 1 - Static local review for the coordinator [C01][C03][C24][C25].
Action: none
Prepared 2026-12-29 13:12. The four outstanding items remain unverified for independent origin within this source set [C01][C11][C12][C13][C14][C15][C18].

## 1. Scope and receipt

Both orders match the digest in their adjacent PASS receipts [C01][C02][C03][C04][C18]. The prior CL131 engineering decision stands and its three source files were outside this review [C01][C16][C17]. I found no contradictory scope evidence in the assigned sources [C01][C03][C12][C14][C15]. Observations below come from ordinary administrative summaries and static program text [C06][C09][C10][C11][C13][C14][C15]. They do not independently attest a running process [C07][C08][C11].

## 2. Evidence and shortest next source

The base program lines 9 to 18 and 39 to 51 locate the environment on newslab-server-241 under /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128 [C06][C13]. Library paths below are relative to lib/python3.10/site-packages within that prefix [C06]. This is a map of earlier evidence, without a host search or a new measurement [C16][C17][C22].

- Gate source. The target is /home/thsxw/cl131/cl149_gate/cl149_gate.py at base line 18 and deployment line 74 [C06][C09]. The outer handoff line 21 records 14560 bytes [C11]. The original observations establish continuity of that path and version across the static checks [C13][C14][C15]. In the CL131 A manifest the sole gate path among 35 entries is a test at line 23 [C05][C18]. The issuer or deployer should provide an independently attributable released module and package revision or immutable release digest, plus a mapping to the target host and this exact installed path [C01][C12][C14]. The coordinator can compare length and digest against the existing observation in its original custody [C11][C14].
- Python. The declared bin/python alias, bin/python3.10 executable and include/python3.10/patchlevel.h are covered in the base program [C06]. The historical binary comparison and the reported 3.10.22 header are distinct evidence [C11][C13][C14]. Obtain the installer's independent build or deployment record tying this prefix, alias, executable and header to the same build [C12][C14].
- NumPy. Version 2.2.6, numpy/__init__.py and the native extension have historical checks, with the extension located at numpy/_core/_multiarray_umath.cpython-310-x86_64-linux-gnu.so [C06][C11][C13][C14]. The installed metadata and record in numpy-2.2.6.dist-info cover selected files [C06][C13]. Request the original package identity and a trusted installation record binding these files and both metadata artifacts to the host prefix [C12][C14].
- h5py. The reported 3.16.0 and h5py/__init__.py rely on observed installed files and h5py-3.16.0.dist-info [C06][C11][C13][C14]. Independent history for that build remains open [C11][C14]. Request the installation or distribution holder's version, package digest and mapping to the observed entry and metadata files [C12][C14]. The base program checks the entry and METADATA against RECORD without establishing independent custody of RECORD [C06][C14].

One authenticated installation record covering all three components would suffice if it resolves those mappings and file identities [C12][C14]. The distribution may be documented by its actual packaging system, without assuming a wheel or a conda package was used [C06][C12][C14]. A repeat scan of the same installation would add an observation and leave attribution open [C13][C14].

## 3. Existing integration

The coordinator must first verify the separate deployment evidence externally [C07][C12]. The original verified function checks the deployment digest format and separation, then compares the supplied runtime to the observed envelope and pinned components [C07]. It does not authenticate the deployment artifact by reading it [C07][C12]. The caller should bind the reviewed deployment evidence itself to deployment_sha256 before using the existing review interface [C07][C12]. In particular the header and distribution records require external review at that step, since the runtime comparison covers the host, interpreter, versions and module map [C06][C07].

The original holder can use the stored base observation in the original domain and a distinct coordinator review once those external links are proven [C07][C12][C14]. This is the first development gate scope with separate subsequent approvals [C01][C03][C07]. A separately approved sibling check could then load the two libraries and verify the module resolutions [C08][C12]. It does not witness the actual scoring process loading the external gate [C07][C08]. This review generated neither a release nor a site request [C16][C17][C22].

## 4. Acceptance, premises and command scan

The frozen plan and inventory include the source and distribution naming controls, the dispatch receipts and the static scope [C16][C17]. The first inventory indexed thirty files, with the expected distinction between source and test and between wheel name and installed metadata, exiting zero with an empty error stream [C18][C19][C20]. This bounded index supports manual review and cannot assert absence in unrelated directories or on a server [C16][C17][C18].

Premises for section 1 are the orders, receipts and current discipline [C01][C02][C03][C04][C24][C25]. For sections 2 and 3 the relevant records are the release manifest, static scripts, outer and base notes, provenance and deployment handoffs [C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15]. The inventory contains their local paths and the remaining background sources [C17][C18]. Directory names and preliminary keyword searches within the assigned ordinary source tree are background, including a slow auxiliary text filter that is excluded from the inventory and conclusions [C22].

Tools include the own-session scanner and its raw streams [C21][C22][C23]. The scanner covered twenty-one calls from the subtask path setup through scanner invocation with zero matched destructive command heads [C21][C22]. It excludes patch payloads, which are the new local inventory, plan and scanner [C16][C17][C21]. Closing tools cover the local receipt hashes, shell completion checks, this document and its v6 gate [C24][C25]. No remote commands or fresh site receipts apply [C17][C22].

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_BIND_AND_PREP_29N.md | 74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_BIND_AND_PREP_29N.txt | d5696f6f4cf82a1d0365e4faf484eedbe0adcff98cee331ad13ac43b4f387fbb
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_ORIGIN_29K.md | 1c499e9671f60f26cbda58f5e810cf26cc6a15fb1a7e8a86b7d69baaf863976d
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_P09_ORIGIN_29K.txt | e5e12d6a1463b42bc95a655ee35fb5fa426c2d38b76dc8d2e177b03efeb1379b
C05 | sha | T5\cl131_post_seed2_tools\SHA256SUMS_CL131_A.txt | ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd
C06 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7
C07 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 2df5f3238662ef0346817e91a0c9e31c581e05e7a1a246fb9f493a5519037066
C08 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 4b6904cefb17ace292db3bffccfb18981b280dabe7b4c392b669e2200bb185fd
C09 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a
C10 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996
C11 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\HANDOFF_P06_OUTER_29I.md | 6c3be62c02e6a6b35e78032cf9af048dd11079d8763afe725b6e976fee9fc51d
C12 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | a6ba224f5f0dd807575491ef3ccd460403685819484554732d3ad5e3c6cefe36
C13 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_BASE_29L.md | 3a830f8a6880359975ff0459ae07ddf901bf71e1498945c596bd710ddb75b384
C14 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_ORIGIN_29L.md | 73055eb2e89e29980ed50b2853373442908979d7e83ce556366b3d981629c8b1
C15 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_DEPLOY_29L.md | ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\PLAN.md | dfe53da6866066604478aab831a00438de5741d561a1e0da59eca5f7ad792585
C17 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\inventory.py | 2199af5edc1fca0d9f30a784bdb047b72d4112ea34726f9864175167af90c692
C18 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\records\inventory.txt | d7124377f584ed5f5afe95de3944940f65f2f4e5ec252f25a4bca7aa64157286
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\records\inventory.err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C20 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\records\inventory.rc | 13bf7b3039c63bf5a50491fa3cfd8eb4e699d1ba1436315aef9cbe5711530354
C21 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\scan_env.py | 1b122a6eadce526d84bb3a1526e91cc57041feb13a88609403bbeec56df0d2e8
C22 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\records\scan_env.txt | 47ccd213725253d27a4fb0c7b03c822389f374576ef727a1eb3103b82ed6333a
C23 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\records\scan_env.err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C24 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C25 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
```
