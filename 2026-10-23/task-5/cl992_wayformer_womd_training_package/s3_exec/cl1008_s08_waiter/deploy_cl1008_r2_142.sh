set -eu
set -o pipefail
export LC_ALL=C
B=/tmp3/thsxw_wf/womd_v1/launch/cl1008_s08_waiter
date '+%F %T %z'
AV=$(df -B1 --output=avail /tmp3 | tail -1 | tr -d ' ')
echo "AVAILABLE_BYTES $AV"
[ "$AV" -gt 10000000000 ] || { echo "PAUSE: /tmp3 avail $AV"; exit 5; }
test -d $B || { echo "STOP: $B missing"; exit 6; }
test ! -e $B/run_r1 || { echo "STOP: run_r1 exists"; exit 6; }
cd $B
sha256sum -c ARMED_FILES.sha256
test ! -e ARMED_FILES_r2.sha256 || { echo "STOP: ARMED_FILES_r2.sha256 exists"; exit 6; }
test ! -e arm_s08_waiter_142_r2.sh || { echo "STOP: arm_s08_waiter_142_r2.sh exists"; exit 6; }
test ! -e mutants_s08_waiter_r2.py || { echo "STOP: mutants_s08_waiter_r2.py exists"; exit 6; }
test ! -e rehearse_s08_waiter_r2.py || { echo "STOP: rehearse_s08_waiter_r2.py exists"; exit 6; }
test ! -e s08_waiter_r2.py || { echo "STOP: s08_waiter_r2.py exists"; exit 6; }
printf '%s\n' \
'H4sIAAAAAAAC/+19/XfiRrJofuav6DjxlUgElgADxkvOYcaed/3ujGfO2LN++wiHI6TG1jUIVhL2' \
'eLPzv7/66NYXwuNkk9xz30WbwSCpu6qrqquqq6t6Rx/fnZ9N31y8Pb+aRq1mfOe2jrvf/L6XDVe3' \
'06G/cJX/Oo7T0t/5vuPYnd43wv7mT7g2ceJGAP6b/5lXt+P6vu34M7/juXLmSLff6/XcWbvve553' \
'0un1T6TruLbXap/0+t7Mdx3P7x77x+2W7LieFGLphsFcxsk0ku6i+Z/xKqzJfrfV7/bcluy2Z17n' \
'2PY6PafXOTnp9KV0/b5sd2cn7tzpnLSPHen1uz7AAzycjux0nX5fiNjuTx/dIJERSuX6qeb1W3IO' \
'75702p7Xbbl2e946sXt+x+73W4BPu2PLvnRcxB36dNoOYNvzbFv6x97cPYYuvShYJ/HR2cfRm+vp' \
'x/PR2fSDM70Z/e3Ne5gDH6c379+d2d2p08FZUJsdz/r+3LVnLUf6bsvxbSBAe+70ZMv15h34Nocx' \
'zOa9ft/2Z9KGu67vya7XcVtd2e1k8ORn6W0SOcUhAYl870569xrMHCh04h737JnTnXcd2bYd+9if' \
'd+Ze3z7ut6Xt9OcnJ71WZ9bq2n7P67SlDwTwO47tzb1ublgLdxN6dwRlvoqW7kKDAPLP2nPPdjxv' \
'3vfbx+683W13em7H9nz4eey2ffvElyf23JMzvwUD7p90Z632cbcPnJ91MxCIfR4AzJxkE2s43+yv' \
'/4aXGy2nuckGvGQz8Gfq/2O7rP9bjtPZ6/8/4/ru26NNHB3NgvBIhg9i5sJM/k68fuvYdl/EgS/F' \
'K0tErYEYfXwnkjspUMuLWEq/AS+w1AizrK7rYhUKkKVTEW/WMoqlL2OxLWogZ8J0Tmbdbutk3mw2' \
'600hPm5CaLx4Eu4cu0aQq8dQRkYsQO08upEvfUBiId1YwutXwL0khhYS0PZl4oJ69TO8ZAJjEOHq' \
'brMGXBI/CMU8Wi3FkS8fjsLNYmGJ1SZZbxKRrESAHT3CG8FC1oUbIhzXj4Eo3j09nAdRnAj5IMMk' \
'btagc9GQm9qr4VGyXLePkrv48+P0cX70uFr60wdHqeQjb4HEzA295ruJFI2LuOb54uD7Vwc1drvi' \
'zVI0PKT0tktWS8DEim8BILY4ijbhNHIOKu82abgHtfzgRcrl9VNytwrbAF40rkTjFTUs8+9ANBrQ' \
'WcMPojw4uKutPd3eNv0H4qdtTETrp39zxF8yoot/q0nvbiUObkYX12B6P1ycie+/BYwXUq7Fcc1z' \
'k1wvR4rg2P/ioLaORWMl1oFvrfEjxn9giCyZBEsZW250Cy+sob15B9wTDWdnV+KfIMi+MOKj5g8H' \
'0NfBQPxsju3GyeSHn+vNH45+do6M+kEJG03dlIf/vef/cpO4QJFpWQL+RP3fa/e29H+n197r/z9F' \
'/1fp+pzS3pYPEA5h9lzHd9udLirtU1LSNw5omvAfMlqpNqCuF4vVY8xWoyWizQJ1tPlueuNMI68N' \
'oOTfN6A9YArOnugtb7WKQEW7ySqCXulFUrkWf48kqlzUy/Tz1l2DTZHUkp3sFVoJWEcESbAKQUOX' \
'BgcDC8LbhWysVwHg9xCsFi6/KcQ5GA6NeBCL4nAfg+QOTQyAcb0EyDOLkyDZYFtheqsNtHHjWEYw' \
'lDoATe5AY8xAJ96TYRLraAX0TJ5OlQEFvRTFYEX9KHhgExcCdUKmlAd2DS0d96KbCvfWDUJQu/gK' \
'o2kRJeA3QKRGSxBl8WZ08VaY1BGuM9AkSi/hrtMBo519x4wlCj5GQZIAEpvQB3w+vn9/zagqMwqm' \
'Ty7mSBYY6WqDFhZpu4ndWzkQWwalWmRY1Yuzjxd/hT8IoxYs16soEavYQpLCUD0Z4/enuFbj1y31' \
'vkUNxBCfNUHDP4ydQWdSW8XN5T3YKBOf1mtx5MErQLDQ5Ob1Jhpws1579wkbj4UA+QN7kZLVIsqB' \
'D7CAm6F8rNcEXKahZdSwhAGC7a3CJAg36MMopySSMhV3+Rl9A/AsXBGtHrHJyG4ZFnUlDuJktTah' \
'E7g/d4MFjM/44KglFTVN+zkEbqIJy7oSh2IBg6F29foBNCWpMupWHk+aIgpThAZYspywu5JHk5Bz' \
'uvgnmOf6Fj8NBSyGL99f/t/zj++nby/eXVwPKt9yBiXoNClTOm1QpIqECVdJkThOD/9gF9QtMmaC' \
'nHFDpoctZOgrtYHO4LzYoW68hilXwgU0gsIkkjShcOKuNkwN9ZB4IwykdJP8DdNtrp3pGpRVHbGI' \
'ZBI9CdItxGt3i4AVgJdudK8gb8L7EJ1I5VamosOw21VyEXksFKrJHUgjkE0C7gAf2AKS/O7icvR2' \
'+vo/PlxPYTpcvLk4PwO8IppV4Criw4/nr88vPlwbO+QE1nXsNBOeLRHcQnsQtiR/f2R3FNcj0i7I' \
'O3CMYi0L2e9i17frTanb//Xhk6MoWOj/+Nn+o3LHj0Hos9hA3/F9sGa5QH3eGIns6cgmoX68A9ed' \
'e0W5DBMF5dGsi4ZIbHBC3eYyiVS/g6zNG3cRyzL02SZ+UrChLzCJbAlobPrZyE7FOU+gn0OhLmLF' \
'z6F+Sf/MQ2pnAtTOGAPjRFETiyBUxOvDnwOAYmD06vW/n7/+j+nr95fX55fX0w+jqytDz7VEfk4G' \
'B0zSioG1QbVVAKPJ5618BewEgSkpbWspRX3aYMtSocJY9rbmR0fD62xpUt2Q9IKdg9jREHkR9Sug' \
'dae+XLjMt25BA6T3R7azpQNUMIveqVdO8x48dH3kxpSmrRGuhL7DA3DSaYICB9rSbaZNNmHwWYt5' \
'BU/ynbcqO2/9K52z44NvxBJ44At0JtzQk8JFJ036DIMMXmpV3SYueeBbXd927yX8jLMnFnIEFoCr' \
'++F1tJH1PFg/uJVsmPgbSae3Wq7B5VDwtLa5hSffDsHfCJPtYUxqM1jHoZWooV+01AYcjDd+1bYb' \
'BR/s/IDgh+grRF6TLJIJr7BlR/IhIIffIjMSgS8I6H66Hl1ei8NYXH16dXV9cf3p+uL9JUyvT3jX' \
'R1NsEuSwDq4pINR01+Bo+HgTbmi5pm6Xa3RD4ubaTe6a/wm+JvknFmIufhQGeEMGo8N+JforSxiN' \
'8dmogx8p5hly8ya6ZtLEoURyvXA9aaa+CvcR4UhT7wn5Yo6N8mofadq4oM8r+nxlZK4Vwt6N7RR6' \
'BC4grSdWiljpihMfJtkwh8eHiw/nFt6XUZS/f3V99v7TtcWxmPyDs/O/Xn56+5YHhTN2KKIm9wty' \
'jmrJNDbJvIE60FC02CLjM0RnZ7sJ3eFonqE1vMHd4swCLEJQpqa5IJ98gUKGGMXrRZDgCzHMRXSS' \
'UH9ESYyomMbr0dU5ihJKDdCtjgD1vb/AxAZE/MADD16tAMBvPfR/IhkjkY6A2ckmCnHUis3sx0uc' \
'Bwi2Ehz6/hpkLWeQdNtsrCX5rVVOBPMQXD5aWRzGA7zR+Ak+s5mQm4OI0njgdO0JjPTs/Pr89fX5' \
'mYHwU7wlTGdhXIIXnz5XQ0OfXjF6vtjEd+CvF3C5QtiH/hH4x7o3QsJgm6cGiTqCYRAZLPJboQM0' \
'/PgVntezmwB6H/vHS61G5R8ZAHo+/tO2O512Of5z3HP28Z//oviPMGEZ89wSt16IEFVIEIWI5n6/' \
'3/LtYw4RwbKLfPGRc1z7ToWGdGQI12ubBSzDYWkqzGejQqqPnjArIj51CmaAaTwFpMDfQMfRDW85' \
'WlGOBIH34zdgRFk4BhaaxSHwHoYwXc+Ta/aWwOyESIIYBuQ0YDAYSjkHHf4k0PBwjARsHgCkiIXp' \
'kmsCnhLorVWEAQdwoUkffvZA2YH6Xzyh/wBuGNxUO600Do1hzJGgxeoWqRFE9C7RgZxhMn6ugEU4' \
'xoHAYCjPmlQoeH38jDT0Ka5csN9EIqJuRgTc8Thl2owo/BUsNwtX8cAlYXB9xoPxj1XgSXnn6fjE' \
'UbagpF4ZUT9QIShEgG6vUJbQAU/c2YI2cu5WUSJDia4p4P8A7h+RAd1wuJmsFEQVkwLbDX6kC+1x' \
'WcZ7Nd6KNodgPAiOLCRv1kD3l6vkDqlB21dBTDs7Aiy6Cn0NQNQROQv/2t0ju3/07voj8RSFZ6TB' \
'xkkAxAeXKCTSEqXR/HLIRMTYNVjVTHiVhTf13pIHq02fNrjqOn6nQn4YC3kurLZjnqm4GknbGFG5' \
'stDJXrqNWCKFgImnYDfn7maRoLM/0WG3Oze+WwQzS+BmiFUVhbMU42GoFvEqC8ttheMmVvajNam9' \
'v3z7N3wuEzO93Z6w22QaFph+oUJL+jEsaUSbLfgl7uaVYntvRlcUwjMajbXTwGgN+oF2k+IJjcbt' \
'erN9Exb6jSxE0OGbvM5rpGvBljGp5Tg4FB27addAfwC9ODalvZGP5/9+Pvp4NXqrhGEIbglvzuG3' \
'aLVK8O/cjekvMnW6CJYB/UKGD5XzRE6PJqTigtrlM3PBS3RzZ4YOYdabd/Izr6PMOtPfEkgUKyd/' \
'wAOcRL6J5CcKEx/YLQLeo8dVq4Ew8MwHHxkF3CKNAtwOYTpZYrbyn+qDkmPN7z3jNRu8ofe9Sfti' \
'Px4exs3Dw8s6uG4H4if0G38O8R8RgOEooAROLWXI6RW/GAjNGAgFlEkDv6topd7ZRakvarzIDfat' \
'186QlvYc0pgi+CF7kpbSZtPIG9qWAJGyh4bBko/qc4iE10vuIQqphV7nFNBRv3BRnDwGnhzS6lVR' \
'0a9eDXq0cEzFXHnhiioAvNwKcDfoaRNMAa5htp5CI6eZfE7UsojoA/eYb4pPOCp+DLOjCgTcNtKw' \
'y9R1jDySlW8r7nlhUtXf2qE1uMJp7SDB4b1fUglS3BgIIxx+b+JmK8yX1k/ZZvE//ylIuGzABF8x' \
'wx8dXITTze9DgdJ1KozttSmGEcb4RgNUX1tMTnmrJdt6LkZOwdifHJyqGPQpmCkF4mB3CPaXL2kD' \
'Xr3htgx81LOVsoHKAkf3IrBGrmHkOVm76wjWu5iIMBAj2moCf+c8ilaRburkm4YrCiimreMVGEqy' \
'f6gLqqB9h87XQHVlpX8RXYvJpgedQ7D1+PuzLcc0KVolpuWo8L+v3l+eUVygSAZm3DPdyr//l8kC' \
'Erk3KBG3+leB5KAyJe0UPq52ueQZV9xF8kdy5VaKbol8L6LJ83wBPMThoWiBX4AMcn4r3182ySrY' \
'82W8diZshbwZ6ie2CekMyiLu55fXH/82Pf8/AMI+0BCrA/Ki0+92+p2q+VY1S3fDqGqN25MVTXfA' \
'3w2grQG0jS9jZRGZEks3JEqsUQ9pj6FCwYNBpgghmy583VKKvl5CWae/Ptdf+lKp26wxGu5ZqWu2' \
'V8/1y2+UOlXNrFQ9YxJwf4opwSA8V59egVd1fX5GGUpOq9051sTikHDqMJSwYSfzOWz4jRI2qlkZ' \
'm6vRu/Pp1Tmg8W50efHm/EpxN8pEAxwdFfBTHknmoQEXx+rmZKydqQkw1oCJ8IPodpjX80pnQCV4' \
'UcIUegL4t+lvlmsTHlkqdj1nD0M5cZuwqieKItMLlKCFnvyLgtSpL5wmpBnkZ7GDr9CDW4QEu/zM' \
'FPUq3ChGrdViARehBvlZE/EjOdKagNrDw6UcBhbRtcuoSdj/yAsR/WYDt18MjGlHJu0p4YdZh371' \
'G3U9oaJ7HPsv4JZyUHeOS20zmdJitZ5zq2Fp6mKKB0aJASbt6ik/dFAYT24Ta+l+NmHxAsaD+wME' \
'wAA0RA6ner3QGIaLCS1DEAZy8IzBlheV+n5AyWJjQCZrrjd5KzrYCswjT4SRxglo90oH5fVy4rDZ' \
'nvNyIY/9bvi4A70NO6GtGHSmcQsAfhmnjE9CGy6PKTwgMfu5epeFXoCGRZDEwDHChP4GBhI4um0C' \
'34M17wPk0eF1F9zByZYbBfNe86j4iJ7c4U298m5e0zcTXr6VyRDEhQQiHmqpseqUgcU7AmZ+/2Sb' \
'8jgTVeggtxHCnnlxH+kDNUZAlt7dgX+/fUdHbTsOeXGvZC9dL2Wcy4mz07Qz6gPw1leG1NoaUwFw' \
'DjPUt1tja/32wSXRUzYCSkJaNxEn0gbYfbZEz40IPDpWlrRYpPvyM0Ya86hecw/nn9dBlN/BWTdh' \
'xEuMioLYnBaAoiCnfeOurJIqphcjIB+29D0r1XyCrKHfRXVNmn+xcv3YXNRzm2HIEOitPkGG6g5p' \
'Uzim+zwLxqwAvQV2tVBxoHI3ZAYrO+Inha4wiEB2xBs7E+rIw468BT/GNIIdQ7y6fv9BGTQWxHC+' \
'Ij/HIwXGO1qG3gvx4A4lIiiawk/1Ta/H4Q4hA7/vg9DH32M5pu8GYyYRM/lQ2j81EEd4OaUsRzQI' \
'c46PlajAT7IYWak7dwa+xooQLLaroMHo1ejy7P3l+ZkiRL3UFym6KQ7lF/C5I1jB++YDmhKlc8BT' \
'p5HdW+IBB0fvN4Fiy9isfyl1RlSizsbELUt1OIdBJ6Y3tif1YtdFfpZ6o7AvEZ02ZoHS6k6B1ki+' \
'jAmokql3VA9IunqaCcEc5u/sRHHa3BCcu+XMd0W41KDy+OYQRFAkhAAlXGoA+YgWShgs7R4sodJZ' \
'iVwccItVhGpkO6ZyAILiuxZlM1AEizJXlIq/x71phDlmj7vwmXeWc06ucjAnFHoOxkpeJ+MGY2+A' \
'+EhDPyTxnKAbhAMSP2c+EDwn5EzdIfJP3VHAKEOl1bQLZACH8Z6z5G7a4qYjbrqYOIHVZGDoBrBm' \
'EJ8pLdj1OXtVR+QswXCwz3z8VgXg9UuEvSLnrbuOzYBJrMiKPB1TFQmwyRK0eIZhaukkvRMuiYvQ' \
'aJLHfMwCO4Nhuqnsw7cZ9vEPMP7Ap2TsDCbg6Gl2tl7EzpbBIUkM9nyVscy32Wq1MFP+1Ivswr9y' \
'rUT+xjHKT0Ha6dnYsTDMAHwv8hUt4y3S2W4e0yjJ9dTURCSKwdqMpwPxwVFrcbV7WMxmFSb0qmL3' \
'wl2jv5ulq4JIULAZ7BhgBv+b0E4M7kHxhpfm68jpvoSulONKdG09VtN1AmufDjhw45fOldJ0eHYG' \
'/X40rQ7IpQGWxk+5lLpk9czcKU6PkdN7ERl7iowYVNpJxu4fRMZdNKnam85nGQvaQREzmTxKGda3' \
'iFQghN1+0TxtK0KomE2ZX3mC/Oo5Wpo+dpq06JKhoG3HdJ5kiHdehHinsINhtprHll7swRe0h3Cv' \
'y7sHeKfX61F2qjC7uJTUt+lOn+7k8nkNvaAkqVAWIBOEen4NnTcb+VdgXizHaadMvnDcaA9YT31N' \
'riqFBGtYeDMbs5zcSKeb3jinuSlSqDNMd61NSu+do4hBy0Ugo3pG8+MX0fz4N9O8s01huHtS5MSW' \
'tvhXCA+9DoyJIlpGBc6KTjOdd5EtpVVGohfpZ7urc/ccnWIH3hoFAr7ixj06U87M/V1o0EAEgBBM' \
'dyQBWB0WncKQkVbpbnIqTFyDkI78RSqV0sV5b7HT6rQoMTwnK8elSfcH8Bq0dTbclMPVMwTaZdPh' \
'R51wn464/6IR9/NbrbsUqErVLWAN/HZoRHreazUfPqdQuWqnPShr0x0xctKtytsgIOnoTl40upP8' \
'6DAoXx5aNfK/wkK0d3px7fxI28JM6wU4/Uf69d3Dc+wXeQB2YV+8tZNvqd+fMU2p6N887s7Ocbeo' \
'mmCg049o+K3cUBXkdKgvWlo5jrLxtGOb2+pv60BUNmzASS+32WLl5LY4XvoxTqMHpGl7gyzKzIoW' \
'Xgd1Ao6K6lVlM9FgsumYDehFiwsqGSipmnRQnT9nUK1fMagXeWJUo5AlWlDVQeaCoKyky/qJRtq0' \
'1aKckX9W1cSbpem8KJJAbSrdj54OKOi0MRg7lS3BupI2SLJ8uUjONzGmaKHyzqWsWXSjikovcvuo' \
'skInp+QHWtZNuzj869WTqvIw1LJav/l490TysYqC2yB0F2L2lMgYZIVrQpZBvHQTLPAhF3cmgfJS' \
'ZcXxqo9y2nDpPrJh/QMrZvxo40cHP47xo4sfPfzo48cJppLa+IEtHGzhYAunQzmm+NHjYpI5Bmco' \
'g+pqoKPSlDNFdjRsTqcYC5hONXHwWRaELVR9KO7DeNEV1oFWoITK9uc9tzRnHcQ1l65+ii8SqeAl' \
'+KvYREloOlM/KOTp66R/+o92tCmWgS60VYBKKOEegWooBO5bpBt5tAbFtLHpvXyKeT6NB07ftifQ' \
'piI3v6YS7olMQEIQtmOjSJur6/MP06vXH3HjHQOrN5TIwmGMG9q1Ljj1oOgHqZXkGNx3lJ26goHD' \
'jARZQx9H5ciuQk9aOlJ+4xQLyXg1OMAktaUbPvHOKv5Ki9viLD90tVYaifcluRAqC/xBN5SgyGaH' \
'ArJBrOum9G2sfYgTFZRNtUGEMjCONENInUSCso05rxA3P9K1MGWvqkCUMVHaKUfDcVSeeBPMllQI' \
'm+lTtcu4kHMMdWHU4blAMGehRZnQYNC5jGh5R43mDKlUte9f3rAvbLQX9rm3t5NzepvUjYLJyoZG' \
'oW0NkbRqTqRBe5JCAKHFfrBzqhHG0N0UW2IcmX7BXdwSjqcI1xgQ+OpyJ5qm0P3NMS8W8lKqRJSK' \
'9TGNfkDSKtZUBavSk1NJxKwbyhxP07BxuOkBK5xqrOpYjS/bkx9GjLOfjClK3GFkUW51zLQ7jEpV' \
'MmUyqHHjy8CKbGdfkdjaWVJlfDy/+vT2+kqxkTfcQOmEPmA6dLbUyXYCrS7oKWGIIhsVFGaqMcuC' \
'WS+MZVddWroJCEb9pR1zkZD+9f97odAfee7Ly+p/Wna3Wz7/xe45x/v6nz+1/sf0g3hNnlinN5/1' \
'enYLC3estGAGK2GUN8unk0hx4z7h3g1GDd6/O0sPBbtDbYZLA3R7MXqAVQ1YVpQr5BGxF0hQjQ1w' \
'xpxWA/00fVjAQyAfsRbH68vj43arUx9wwAnPl1DlPOBhZPVHpbKjfr/TwsMT6TgxAEzFRcr9JgS7' \
'5FU3qM/sJA4wucGCTwDLn8KwO7XRrEgyHIp7KdcAFANbgFIQ3p6WoxDqWAcV2B2yG+ImZCiwmGhU' \
'cGW4VAUHwOQBfD68f/tWxMJs2yKmzI9ISgZZnRrKEPhEGDBLFpMic35opJgajPc5tJ45S6c7TuUg' \
'yrbSmJHFUSI9Rizy3iR08A0mMahUzs0ag+/vrj9Oby4uz97fCN6L42ibEYs05TxbHp2S00VUMFcR' \
'j9JdIP+egMBgBJCW4A0isTmZQPdxVEwvItP6HI40oDYND0R465gDMIal9YsiCva7I7Ck/EyWJ4vt' \
'FdKdQHU0qML5BttgNE+VoNDJPqmLQKe/AW10cZGrM8NZ8rvgiI+uP11Nz87fjv4m0iB4x9LA1baq' \
'mgPsWSv5X6xub3FdiuOk3o5TbwXwoKypWKSpFMJE/8fKJIeDmphkvNKOBp1osJCJ5BANw+QpTQB6' \
'tORNDyYwiwvl6rq59MQ/VW7lRkuufgoB9ewEwTQwAYBv2gMlSKWoBI1UiFe8BOXBUq0dTRhC19AV' \
'P7QeUUcZ8M5lnjGn2bJ2mLL8KrgFvjJL5SkXgkUwLegAJtRfPkowIJAW6cGrD4EfuI14GYi/byQS' \
'Efedi3V7WDGZljBiXdlzRWRFZZkd8nd28TF/uB8mWcP6JesXAz0wT8EpRIJoXzatJXOj2zXWplkC' \
'y3+Q89bL6suoqOwM5s/bi8tzkNM3I3AsgWi6m6b+YrbsFtkK9Q++2/Rf8g/MrhimDfDjH0Dh5ibx' \
'6vQLqLXE9DxYVKKpaQvbHti2+NGGNW4N1dHbHGAjf5YjnhTDZ93CjWi1ub2DmWF3p4iLA37LUVYl' \
'U6u5mEGnCdEcRbebJbjDH/BXBMtmd910fX/qqvtmMaFV/n2D+V3KX654N5fqWngZ6CwX66FBHPvl' \
'YO0cDH6hmiiW0y/WQbo8Oxg0m9YBo8zfefrj9y9GNdRyOq0qJBwWyFbZtJwcmzyt5ZAyaLJeyoyv' \
'7Cgr96vqom1jHLOiWa4isKqds6tdoWiwsmV/V9NSaWFV4679HL4qKVm/zEVlzN/iHB/wzH+8W8W0' \
'ET5buOE9Bf5jVg5kDMneaTv34eIMN81cFNJ1k4QU4ccY0ak48QVnS6pqB1REXDw3JlV6FUFNjuWh' \
'aQY3qXf07rheO/9rORkvd4ZMOeuQQ5100M0gH7AsJNHqOkaY20yq4rtbGqSJB79m+oCP0QH3Iklz' \
'EchCJ5kOK+kSN9a/zXoziFekGTjHM15Lb6giz3E6ABqViYFjS/zww/2jQvD+sblZIwx6NOTnOEuG' \
'nGVEmFmiXWf9OFT6q3zWyflfgXDuzoLMXIDv/nFrSY75yz+HuTTZuY7vURb0PH4KPRPugZSFKzNX' \
'NrpaK0uPOZEYWNRE9yjSR+GpgeBXjCx5kmMm8AnfSSHopMLcYOk8Jq6ZwPF+ee5sl7zw5PI5K0tU' \
'85ENwGW+RYzTrIo1pQnzjgNryD1omp1Wgp6CaadEuXOpDFWRAm1+qVK1Xl1Ni0WrZe7BtJ2x5whW' \
'gwORMNm5tNURf/mLaNkwyplh1IvZ7ndapmaFEP9dvhgW8OWSnlLGqdvU1gUYnQ4c9zgsPMxsCJS/' \
'lQl8Q05hrfZQF21bXIQfDzFLFN5xkwSUiCXuVXYojuTBxQOjsqTQdAeK+Vw6xapupV7UkEpMUsU3' \
'dJugI6ek+HI73poLePARFxaz8CXurSLRwcEBHiqdBdbY87wcvTtnnuCh18pZRE9a7UyQzTzVhDRR' \
'jPVR0fJzUm9CtxySs+jcKiArVtpQ6uCYK5gnVv6WrryhRnjg1ZAlJz2qJ38IVpa+ns04Ngf6MC1Y' \
'IR/ScQOHcUYyvRWAtQurhBGrF0oCdk2iw5iy57HeAgiXnwK0D8NUHTIiTMAhfuPyd4Kl0ui3jmTC' \
'tY/xuC3qlLJeTsofG8gMlLtJmps//xcS84FTadUAIZIrFP/asVJq/CwARQpE3lDJA1dFJG6wGCKw' \
'caMN3uWkMAfxTXymM1PXG2eKZwSamXy+zhlpHTWB9QsdCgHrAvL99emaQEXM10jlD+OmlTMjV1SR' \
'r0/Ip7Uu0tqVYiZ+1mF6uhW9Nkl7Ufsv76+oCpN2WKpBGIR8g0cyUAKqsmuLdRNVB5llCyCqCKNP' \
'hw9y4H6Ve9Nw1+t4CFTlZ2yah178YIUrPAZcRvAF9EsSG5Nno8W/90lmz9LpRTRiEX7pWWi4sZQ7' \
'PQwViv0VgHz8mAZr5puz4Grujwct3BUsZkZXiBC3qTghTcmQOpKB/n9QtPInHVcfZMeW7TjkMDeU' \
'Ko8jPTJRuxHb5uXX+R8v9EHK9RSVjshvdkZy2kgnaBR8km2/BOOetfKJvkCvNvr1z8VhB8+e/FSK' \
'JdbQmbBr2TG+NU78wIHwsEtMxp3gujqg8cc0e0LpR5RymPR6n1h9TtfOdAGud06+vZJU89E5akcw' \
'ytGE6vnQ/O5mXAZAV4995VVFmOmhrw1mWN/i0mP6nsHVvcMwNRpBOHWnQMth7mjnWq4g8yunMteK' \
'2ur3Oly6qgDv1xyMXJ0T8ZsOeNZ8NnYG3430kNs/lNUPMgrmgWRGVzKZ8j9V/fYwzN6gQ37TcVQc' \
'0lw4qbdWwc7f+Uzo2k7Wkq5o1ZAsujrzq5O4pWtGwYvh+lrt0egxa8oGMYcVMJKmgmUYXRhs0bJF' \
'wTa12z3lNKDs9GeEgNY93kHi9Njl6seE57eY2BEnVaAxIopnWDsFUKdCEQV/bRMQPSSmYGJjDjMa' \
'kpo+dnr4NQrUfu1R1WUEliCylCycf6uuswReikWOBtTBFGYmV83nXtNsGaq/lopXT+N8xIKwBisC' \
'OCDJ+VUdHVhsrz2KMCoKwjmZJSeXZItLsvmsfD4jo9rjLGXIAAYFZVw6prygfDMRUy+bEa2XQXFv' \
'yVqFvOH4s0T/bPCa2FGlLKYwqhV2JpTbk0sB8PPQhuTW4Kj1okh5aSAaeP7yV6Y5EQVVO4UaE/de' \
'Uj4d7YVIWHsCargzg8cP6QDbgDfreL+V0spNlXZ/09aHGZb25rKxlqUhk4ht9jwrFc8qhmcUxJRs' \
'X5Vi2tYWL2DQM0KaAVdGhkDl3mDN3a5tjRMz0Ms+VTHfTmXIT/N5oWXH6tee/F576bn0X+td7z+6' \
'3n28Y2vVyMjT1tUgtKm6Ne6sXohOlIfPqU5U3zXiF508n8Lv5OF3a7uPlN9CLTvs5abLn1NdTat7' \
'p0I1XcA3Jf9xf27x/tpf+2t/7a/9tb/21/7aX/trf+2v/bW/9tf+2l/7a3/tr/21v/bX/tpf+2t/' \
'7a/9tb/21/7aX/trf+2v/bW/9tf/7Ov/AS9U8tAAoAAA' | base64 -d | tar -C $B -xzf - ARMED_FILES_r2.sha256 arm_s08_waiter_142_r2.sh mutants_s08_waiter_r2.py rehearse_s08_waiter_r2.py s08_waiter_r2.py
printf '%s\n' \
'6db3942e13b9f7f81d505dc14130229d397f5b004e55ec1c825ef76f0408e6fb  ARMED_FILES_r2.sha256' \
'6b7126632f5fb95de9bf45bef8b4efaf1b3c4f097a06e8a4f10c54ef8b9734ba  arm_s08_waiter_142_r2.sh' \
'bae02f00ec4b43ad5e4923ef5e972c97d9014c43c1042c67339ba98fda51b2e1  mutants_s08_waiter_r2.py' \
'82d1ffb582fa7200bfef6d4a242e6c784b678da557d516aa03e44863fab582f8  rehearse_s08_waiter_r2.py' \
'e862867a2e63bc450c471749948eead8e36b9af149351ec86db38add14e46188  s08_waiter_r2.py' | sha256sum -c -
chmod a-w ARMED_FILES_r2.sha256 arm_s08_waiter_142_r2.sh mutants_s08_waiter_r2.py rehearse_s08_waiter_r2.py s08_waiter_r2.py
sha256sum -c ARMED_FILES_r2.sha256
ls -la $B
echo DEPLOY_CL1008_R2_OK; date '+%F %T %z'
