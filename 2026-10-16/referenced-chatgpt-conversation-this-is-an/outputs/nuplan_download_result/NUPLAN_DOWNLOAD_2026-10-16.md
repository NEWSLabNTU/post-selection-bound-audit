# nuPlan v1.1 authorized archive download report

- Start time: 2026-10-16T21:24:51+08:00
- Runner PID: 3810952
- Destination: `/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan`
- Initial disk: `/dev/sda1        15T  3.8T   11T  27% /mnt/disk1`
- Expected manifest: `/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/manifest/SUMMARY.json`
- Expected/actual manifest SHA256: `2b1b0433567a9db85fcf8375bde563c86691a505a80827287a678d7fd9b3d9c5`
- Download concurrency: 1

## Map package

- Official documentation: https://github.com/motional/nuplan-devkit/blob/master/docs/dataset_setup.md
- Documented map version/layout: `nuplan-maps-v1.0` / `nuplan-maps-v1.0.json` plus four city map directories.
- Result: **未下载，待用户处理**.
- Reason: the official document directs users to an authenticated download page and does not provide a public anonymous map-package object URL. No URL was guessed and no map HEAD/download was attempted.

## DB archives

### train_boston

- URL: https://motional-nuplan.s3.ap-northeast-1.amazonaws.com/public/nuplan-v1.1/nuplan-v1.1_train_boston.zip
- Expected bytes: 38161149300
- Expected ETag: `"99a4a5c487c1ffb8d2fdc3321cbea2c5-4550"`
- Expected DB members: 1647
- Expected recordings: 234
- HEAD HTTP status: 200
- HEAD Content-Length: 38161149300
- HEAD ETag: `"99a4a5c487c1ffb8d2fdc3321cbea2c5-4550"`
- Disk available before download: 11562733481984 bytes
- Required threshold: 1038161149300 bytes (object + 1 TB)

## Map package transfer addendum

- Source: 用户登录官网后下载到本机，由执行方传输
- Local source: `C:\Users\12254\Downloads\nuplan-maps-v1.0.zip` (not deleted)
- Server destination: `/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/maps/nuplan-maps-v1.0.zip`
- Size: 970997691 bytes (0.904312 GiB)
- Local/server SHA256: `0eb3c9e74bbd64bf5ab7eb869e2da14d98a14ab2f803a3d4880d1e04aaad108c` (matched)
- Transfer: rsync partial/append-verify to `.part`, limited to 10 MiB/s; renamed only after verification
- Read-only ZIP member listing: `/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/manifest/nuplan-maps-v1.0.unzip-l.txt`
- ZIP members listed: 17
- Result: verified; not extracted

## Stop/completion

- End time: 2026-10-16T21:53:23+08:00
- Final disk: `/dev/sda1        15T  3.8T   11T  27% /mnt/disk1`
- Status: COMPLETED
- No archives were extracted or opened as databases; no SQL, conversion, or training was performed.

## Concurrency adjustment

- New manager start: 2026-10-16T21:54:53+08:00
- Boston curl was preserved and adopted; the old serial manager alone was stopped.
- All downloads, SHA256, and `unzip -l` checks run with `nice -n 19 ionice -c3`.

### Concurrency test results

- Baseline Boston-only: 1258632.53 B/s; whole-host iowait 0.059%; network RX 1310370.88 B/s.
- 2 downloads: Boston 1088694.04 B/s; Pittsburgh 1122695.40 B/s; total 2211389.44 B/s; iowait 0.064%; network RX 2289903.61 B/s.
- 4 downloads: Boston 1067048.96 B/s; Pittsburgh 1001276.30 B/s; Singapore 1114790.12 B/s; test 998117.83 B/s; total 4181233.21 B/s; iowait 0.095%; network RX 4336846.38 B/s.
- 4-vs-2 total-speed gain: 89.08%. Iowait rise vs baseline: 0.04 percentage points.
- Final concurrency: **4**. Decision: 4-vs-2 gain 89.08% and iowait rise 0.04 pp passed thresholds.
- Revised raw-download ETA at measured selected speed: 2026-10-20T06:19+08:00 (about 3.33 days, excluding final checksum/listing overhead).

## Concurrent manager stop

- Time: 2026-10-16T23:01:41+08:00
- Reason: train_boston: size mismatch after curl exit 5977053733 != 38161149300
- All terminations, if needed, were limited to this manager’s recorded PIDs; `.part` files were retained.

## Resilient resume authorization

- Started: 2026-10-17T10:04:16+08:00
- Diagnosis: Boston ended with curl exit 56: `OpenSSL SSL_read: Connection reset by peer, errno 104`; HTTP was 200 and only 5,977,053,733 of 38,161,149,300 bytes were present. This is a retryable transport interruption.
- Audit note: the prior adopted-process manager recorded exit 0 because it could not obtain the orphaned curl return code; curl stderr is authoritative and shows exit 56.
- Retry policy: up to 20 automatic retries per object; delays 1, 2, 4, 8, then 15 minutes capped; HEAD/ETag/Content-Length and disk threshold checked before every attempt.
- True stops are isolated per object; other objects continue. Four single-connection downloads are maintained. All download/hash/list operations use nice 19 and idle I/O priority.
- Full-file validation adds locally calculated S3 multipart ETag before final rename.

### First resilient resume confirmation

- Confirmed at: 2026-10-17T10:05:09+08:00
- All four objects passed a fresh HEAD check with unchanged Content-Length and ETag before resuming.
- Boston: 5,977,053,733 -> 6044985893 bytes.
- Pittsburgh: 3,979,567,104 -> 4047384576 bytes.
- Singapore: 3,407,515,648 -> 3470835712 bytes.
- Test: 3,005,145,088 -> 3062108160 bytes.
- Result: first resume successfully started from the retained `.part` offsets and produced new bytes; final success remains contingent on full-size, multipart ETag, SHA256, and ZIP/member validation.

### train_pittsburgh first resume attempt

- Start/end: 2026-10-17T10:04:18+08:00 / 2026-10-17T17:38:04+08:00
- curl exit: 0; HTTP: 206; bytes now: 30620248893/30620248893
- Result: reached full size

### train_pittsburgh resilient completion

- Bytes: 30620248893
- S3 multipart ETag: `6d9100ba0b89c9b0e997cf99c1ef739e-3651` (matched; chunk 8388608 bytes, 3651 parts)
- SHA256: `70bfb1fd12e41726e4c64f8565f29211ef7bd25374dc12b3b4a1afd01af8593e`
- DB members: 1560 / 1560; recordings: 204 / 204
- Completed: 2026-10-17T17:43:37+08:00

### train_singapore first resume attempt

- Start/end: 2026-10-17T10:04:18+08:00 / 2026-10-17T18:48:12+08:00
- curl exit: 0; HTTP: 206; bytes now: 34959594178/34959594178
- Result: reached full size

### train_singapore resilient completion

- Bytes: 34959594178
- S3 multipart ETag: `fd44464d9ce2e3439b1124838f0f2890-4168` (matched; chunk 8388608 bytes, 4168 parts)
- SHA256: `fd29dc9fd4933718df24ed89c6e19f8fb99c7ba5e220ea8cf976da5955c4cdea`
- DB members: 2396 / 2396; recordings: 343 / 343
- Completed: 2026-10-17T18:54:56+08:00

### train_boston first resume attempt

- Start/end: 2026-10-17T10:04:17+08:00 / 2026-10-17T19:02:57+08:00
- curl exit: 0; HTTP: 206; bytes now: 38161149300/38161149300
- Result: reached full size

### train_boston resilient completion

- Bytes: 38161149300
- S3 multipart ETag: `99a4a5c487c1ffb8d2fdc3321cbea2c5-4550` (matched; chunk 8388608 bytes, 4550 parts)
- SHA256: `444cdb40bfb8490839e3d2d50fb6519622e1e7094be805456cada46301d53690`
- DB members: 1647 / 1647; recordings: 234 / 234
- Completed: 2026-10-17T19:10:18+08:00

### train_vegas_2 first resume attempt

- Start/end: 2026-10-17T18:48:12+08:00 / 2026-10-17T22:48:09+08:00
- curl exit: 56; HTTP: 200; bytes now: 18482798235/152025130331
- Result: interrupted; retry policy applies
- stderr: `curl: (56) OpenSSL SSL_read: Connection reset by peer, errno 104`

### test first resume attempt

- Start/end: 2026-10-17T10:04:19+08:00 / 2026-10-18T04:53:46+08:00
- curl exit: 0; HTTP: 206; bytes now: 95919476643/95919476643
- Result: reached full size

### test resilient completion

- Bytes: 95919476643
- S3 multipart ETag: `52f236c947c62cdfad16fd2ddd7a76f1-5718` (matched; chunk 16777216 bytes, 5718 parts)
- SHA256: `8e1424069ca71db1053da10feadff390ad7400823badf6dc1587cede2c634a2a`
- DB members: 1349 / 1349; recordings: 132 / 132
- Completed: 2026-10-18T05:15:29+08:00

### train_vegas_3 first resume attempt

- Start/end: 2026-10-17T19:02:57+08:00 / 2026-10-18T14:45:52+08:00
- curl exit: 0; HTTP: 200; bytes now: 151596886608/151596886608
- Result: reached full size

### train_vegas_1 first resume attempt

- Start/end: 2026-10-17T17:38:05+08:00 / 2026-10-18T14:50:45+08:00
- curl exit: 0; HTTP: 200; bytes now: 154406370335/154406370335
- Result: reached full size

### train_vegas_3 resilient completion

- Bytes: 151596886608
- S3 multipart ETag: `923d58e73c9a7c2cc5cafb79ff40a685-9036` (matched; chunk 16777216 bytes, 9036 parts)
- SHA256: `0a5f74f7ee7f28cd3dfe1a98e47a4d8219c567679c45f401099e32bd1eb1dc11`
- DB members: 1812 / 1812; recordings: 86 / 86
- Completed: 2026-10-18T15:18:24+08:00

### train_vegas_1 resilient completion

- Bytes: 154406370335
- S3 multipart ETag: `f0485f4985986d34a4bcf5b017722fb5-9204` (matched; chunk 16777216 bytes, 9204 parts)
- SHA256: `17b29418e98a9d8214786e25c345a81d1196bb0e25f14ea6f4d3e1b9201282fb`
- DB members: 1750 / 1750; recordings: 103 / 103
- Completed: 2026-10-18T15:51:34+08:00

### train_vegas_4 first resume attempt

- Start/end: 2026-10-17T22:48:10+08:00 / 2026-10-18T18:34:36+08:00
- curl exit: 0; HTTP: 200; bytes now: 143595811311/143595811311
- Result: reached full size

### train_vegas_4 resilient completion

- Bytes: 143595811311
- S3 multipart ETag: `40c4a05c8e65bb7608a2436591432eb7-8559` (matched; chunk 16777216 bytes, 8559 parts)
- SHA256: `56dce8a573feee1303e8b23b255b0031af948cf90c81a2a2ab0226759463d968`
- DB members: 946 / 946; recordings: 118 / 118
- Completed: 2026-10-18T19:04:25+08:00

### train_vegas_5 first resume attempt

- Start/end: 2026-10-18T14:45:53+08:00 / 2026-10-18T21:48:03+08:00
- curl exit: 56; HTTP: 200; bytes now: 36273362468/136371675016
- Result: interrupted; retry policy applies
- stderr: `curl: (56) OpenSSL SSL_read: error:0A000126:SSL routines::unexpected eof while reading, errno 0`

### train_vegas_2 resilient completion

- Bytes: 152025130331
- S3 multipart ETag: `196c5c485ab948d47e7decc4f7bf6ffc-9062` (matched; chunk 16777216 bytes, 9062 parts)
- SHA256: `1112ed436ce34c0e90a6c7535de89489ada83c71031466b18ad5dccf0977121f`
- DB members: 1926 / 1926; recordings: 101 / 101
- Completed: 2026-10-19T02:24:26+08:00

### val first resume attempt

- Start/end: 2026-10-18T18:34:36+08:00 / 2026-10-19T08:39:30+08:00
- curl exit: 0; HTTP: 200; bytes now: 96957279835/96957279835
- Result: reached full size

### val resilient completion

- Bytes: 96957279835
- S3 multipart ETag: `44b64699fa6f4ddc48a7157787bcbb73-5780` (matched; chunk 16777216 bytes, 5780 parts)
- SHA256: `95681241f950aed0826fdef220ed529f3daffdcea09cb93c9cd977b8e9c86e4e`
- DB members: 1381 / 1381; recordings: 142 / 142
- Completed: 2026-10-19T08:57:21+08:00

### train_vegas_6 first resume attempt

- Start/end: 2026-10-18T14:50:46+08:00 / 2026-10-20T00:02:19+08:00
- curl exit: 0; HTTP: 200; bytes now: 175541219902/175541219902
- Result: reached full size

### train_vegas_5 resilient completion

- Bytes: 136371675016
- S3 multipart ETag: `da4faad649eda4cf0314ff3ea5448e1b-8129` (matched; chunk 16777216 bytes, 8129 parts)
- SHA256: `d932fb24a56116ec33388e4fefa5b6cf1d95837ee57f93f906f7f78681e0904c`
- DB members: 562 / 562; recordings: 85 / 85
- Completed: 2026-10-20T03:28:38+08:00

### train_vegas_6 resilient completion

- Bytes: 175541219902
- S3 multipart ETag: `9d562e3f0d2fec70a47a5e54dc6f9544-5232` (matched; chunk 33554432 bytes, 5232 parts)
- SHA256: `f570a52a31a45c584d12a1e5dae9e55cc6265bf4772c03e6db3585ab8a0c6982`
- DB members: 581 / 581; recordings: 101 / 101
- Completed: 2026-10-20T07:22:09+08:00

## Resilient manager final status

- Ended: 2026-10-20T07:22:18+08:00
- Completed objects: 11/11
- Hard-stopped objects: none
