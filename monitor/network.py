"""Network throughput monitoring helpers."""

import threading
import time

import psutil


_lock = threading.Lock()
_previous = psutil.net_io_counters()
_previous_time = time.monotonic()


def get_network_speed() -> dict:
    """Return upload and download speeds in MiB/s since the previous sample."""
    global _previous, _previous_time
    with _lock:
        current = psutil.net_io_counters()
        now = time.monotonic()
        elapsed = max(now - _previous_time, 0.001)
        mib = 1024 ** 2
        result = {
            "upload": round((current.bytes_sent - _previous.bytes_sent) / elapsed / mib, 3),
            "download": round((current.bytes_recv - _previous.bytes_recv) / elapsed / mib, 3),
            "sent_total": round(current.bytes_sent / mib, 2),
            "received_total": round(current.bytes_recv / mib, 2),
        }
        _previous, _previous_time = current, now
        return result
