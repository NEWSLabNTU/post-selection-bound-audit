"""One bounded child process for a single extraction; no queue or retry.

The parent authenticates small control inputs before starting the child. The
deadline starts before that authentication and covers native initialization,
data access, calculations and output commit. Blocked native calls are terminated.
A deadline during commit may leave an incomplete unique directory; summary.json
is written last and only a successful child exit makes an attempt complete.
"""
import multiprocessing
import time

from formal_data_boundary_v2 import BoundaryError, require


def _child(connection, worker, arguments):
    try:
        result = worker(*arguments)
        connection.send(("ok", result))
    except (BoundaryError, KeyError, ValueError, OSError) as exc:
        connection.send(("boundary", str(exc)))
    except Exception as exc:
        # Transmit unexpected failures to the parent, never treat them as success.
        connection.send(("unexpected", type(exc).__name__ + ": " + str(exc)))
    finally:
        connection.close()


def bounded_call(worker, arguments, deadline):
    require(time.monotonic() < deadline, "extraction time budget exceeded before start")
    context = multiprocessing.get_context("spawn")
    receive, send = context.Pipe(duplex=False)
    process = context.Process(target=_child, args=(send, worker, arguments), daemon=False)
    process.start()
    send.close()
    response = None
    try:
        while process.is_alive():
            remaining = deadline - time.monotonic()
            require(remaining > 0, "extraction time budget exceeded; child terminated")
            if receive.poll(min(0.02, remaining)):
                response = receive.recv()  # Child sends only a small completion summary.
                break
        process.join(max(0.0, deadline - time.monotonic()))
        require(not process.is_alive() and time.monotonic() < deadline,
                "extraction time budget exceeded; child terminated")
        if response is None and receive.poll():
            response = receive.recv()
        require(process.exitcode == 0 and response is not None, "extraction child failed without completion")
        status, value = response
        if status == "boundary":
            raise BoundaryError(value)
        if status != "ok":
            raise RuntimeError("extraction child failed: " + value)
        return value
    finally:
        if process.is_alive():
            process.terminate()
            process.join(0.5)
        if process.is_alive():
            process.kill()
            process.join(0.5)
        receive.close()
        process.close()
