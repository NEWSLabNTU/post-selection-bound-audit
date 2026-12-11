### Writes and retained files

| File | Retained bytes | Write s | Write MB/s |
| --- | ---: | ---: | ---: |
| `payload_01.bin` | 4,294,967,296 | 38.180 | 112.49 |
| `payload_02.bin` | 4,294,967,296 | 39.283 | 109.33 |
| `payload_03.bin` | 4,294,967,296 | 38.391 | 111.87 |
| `payload_04.bin` | 4,294,967,296 | 38.240 | 112.32 |
| `payload_05.bin` | 4,294,967,296 | 38.280 | 112.20 |
| `payload_06.bin` | 4,294,967,296 | 40.237 | 106.74 |
| `payload_07.bin` | 4,294,967,296 | 39.449 | 108.88 |
| `payload_08.bin` | 4,294,967,296 | 39.331 | 109.20 |
| Total | 34,359,738,368 | 311.391 | 110.34 |

The write sequence occupied 311.495 s of wall time, including the intervening direct-I/O capability check.

### Read measurements

| Round | Pattern | Readers | Start → recorded end (Taipei) | Useful bytes | Read s | MB/s | Completed requests | Median ms | P95 ms |
| ---: | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | sequential | 1 | 00:14:35.156 → 00:15:16.766 | 4,294,967,296 | 41.608 | 103.23 | 1,024 | — | — |
| 1 | sequential | 8 | 00:15:16.774 → 00:16:12.003 | 6,316,621,824 | 55.227 | 114.38 | 1,506 | — | — |
| 1 | random | 8 | 00:16:12.011 → 00:17:07.221 | 434,970,144 | 55.208 | 7.88 | 1,008 | 401.202 | 680.626 |
| 1 | random | 16 | 00:17:07.234 → 00:18:02.787 | 492,362,038 | 55.550 | 8.86 | 1,141 | 743.529 | 1134.866 |
| 2 | sequential | 1 | 00:28:02.987 → 00:28:41.932 | 4,294,967,296 | 38.943 | 110.29 | 1,024 | — | — |
| 2 | sequential | 8 | 00:28:41.940 → 00:29:37.163 | 6,220,152,832 | 55.220 | 112.64 | 1,483 | — | — |
| 2 | random | 8 | 00:29:37.171 → 00:30:33.119 | 362,043,602 | 55.946 | 6.47 | 839 | 483.929 | 832.210 |
| 2 | random | 16 | 00:30:33.132 → 00:31:28.984 | 324,501,536 | 55.850 | 5.81 | 752 | 1087.422 | 1794.118 |

The second round started 600.060 s after the first round finished.

### Read telemetry

| Round | Pattern | Readers | eno1 RX MB/s | eno1 RX packets/s | SSHFS CPU, % of one core | SSHFS user / system s | Ping replies | RTT min / mean / max / mdev ms |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | sequential | 1 | 108.21 | 71,868.7 | 9.16% | 0.76 / 3.05 | 0/10 | — |
| 1 | sequential | 8 | 120.42 | 79,646.6 | 9.25% | 1.02 / 4.09 | 0/10 | — |
| 1 | random | 8 | 8.34 | 5,693.9 | 1.43% | 0.16 / 0.63 | 0/10 | — |
| 1 | random | 16 | 9.44 | 6,448.0 | 1.64% | 0.16 / 0.75 | 0/10 | — |
| 2 | sequential | 1 | 115.62 | 76,777.9 | 9.71% | 0.73 / 3.05 | 0/10 | — |
| 2 | sequential | 8 | 118.60 | 78,449.0 | 9.14% | 0.98 / 4.07 | 0/10 | — |
| 2 | random | 8 | 6.86 | 4,689.4 | 1.22% | 0.13 / 0.55 | 0/10 | — |
| 2 | random | 16 | 6.23 | 4,259.5 | 1.15% | 0.13 / 0.51 | 0/10 | — |

### Same-offset cache control

| Operation | Useful bytes | Read s | Payload MB/s | eno1 received bytes | RX / payload |
| --- | ---: | ---: | ---: | ---: | ---: |
| buffered prime | 122,343,168 | 1.577 | 77.60 | 100,957,102 | 0.825196 |
| buffered repeat | 122,343,168 | 0.017 | 7195.54 | 0 | 0.000000 |
| direct same offsets | 122,343,168 | 1.458 | 83.94 | 128,309,145 | 1.048764 |
