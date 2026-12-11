case "${SSH_CONNECTION:-}" in *" 10.4.42.241 22") ;; *) exit 3;; esac
umask 077
scratch=$(/usr/bin/mktemp -d /dev/shm/sf_autobot_241_20261118_XXXXXXXX) || exit 4
case "$scratch" in /dev/shm/sf_autobot_241_20261118_????????) ;; *) exit 4;; esac
cleanup() {
    result=$?
    trap - EXIT
    /usr/bin/timeout --kill-after=1s 3s /bin/rm -rf -- "$scratch" || exit 74
    exit "$result"
}
trap cleanup EXIT
trap 'exit 75' HUP INT TERM
ulimit -f 4096 || exit 4
/usr/bin/timeout --kill-after=5s 590s /usr/bin/nice -n 19 /usr/bin/env -i \
    PATH=/usr/bin:/bin HOME="$scratch" XDG_CACHE_HOME="$scratch" LC_ALL=C \
    TMPDIR="$scratch" TMP="$scratch" TEMP="$scratch" \
    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
    CUDA_CACHE_DISABLE=1 PYTORCH_CUDA_ALLOC_CONF=backend:native \
    CUDA_VISIBLE_DEVICES=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f SSH_CONNECTION="$SSH_CONNECTION" \
    /home/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python -I -S -B -u -
