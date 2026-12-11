"""One verbose diagnostic using the same existing Windows key and preflight."""
import server_preflight_v1 as preflight
import server_preflight_native_v1

preflight.SSH.insert(1, '-vv')

if __name__ == '__main__':
    raise SystemExit(preflight.main())
