"""Disk monitoring helpers."""

from pathlib import Path

import psutil


def get_disk_usage() -> dict:
    """Return usage for the filesystem hosting this application."""
    usage = psutil.disk_usage(str(Path.cwd().anchor))
    gib = 1024 ** 3
    return {
        "usage": round(usage.percent, 1),
        "total": round(usage.total / gib, 2),
        "used": round(usage.used / gib, 2),
        "free": round(usage.free / gib, 2),
    }
