"""General system information collection."""

import platform
import socket
import time

import psutil


def _format_duration(seconds: float) -> str:
    """Return a friendly duration such as '2d 3h 14m'."""
    minutes, _ = divmod(int(seconds), 60)
    hours, minutes = divmod(minutes, 60)
    days, hours = divmod(hours, 24)
    return f"{days}d {hours}h {minutes}m" if days else f"{hours}h {minutes}m"


def get_system_information() -> dict:
    """Collect stable details about the computer and its operating system."""
    return {
        "hostname": socket.gethostname(),
        "os": f"{platform.system()} {platform.release()}",
        "os_version": platform.version(),
        "uptime": _format_duration(time.time() - psutil.boot_time()),
        "boot_time": psutil.boot_time(),
        "current_time": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
