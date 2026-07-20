"""Memory monitoring helpers."""

import psutil


def get_memory_usage() -> dict:
    """Return physical RAM usage and capacity in GiB."""
    memory = psutil.virtual_memory()
    gib = 1024 ** 3
    return {
        "usage": round(memory.percent, 1),
        "total": round(memory.total / gib, 2),
        "used": round(memory.used / gib, 2),
        "available": round(memory.available / gib, 2),
    }
