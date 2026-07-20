"""CPU monitoring helpers."""

import platform

import psutil


def get_cpu_usage() -> float:
    """Return total CPU utilisation as a percentage."""
    return round(psutil.cpu_percent(interval=None), 1)


def get_cpu_frequency() -> float | None:
    """Return current CPU frequency in MHz when the platform exposes it."""
    frequency = psutil.cpu_freq()
    return round(frequency.current, 0) if frequency else None


def get_cpu_temperature() -> float | None:
    """Return the first available CPU temperature in Celsius, if supported."""
    try:
        sensors = psutil.sensors_temperatures()
        for entries in sensors.values():
            if entries:
                return round(entries[0].current, 1)
    except (AttributeError, OSError):
        pass
    return None


def get_cpu_information() -> dict:
    """Collect CPU identity, capacity and current load."""
    return {
        "name": platform.processor() or "Unknown CPU",
        "usage": get_cpu_usage(),
        "frequency": get_cpu_frequency(),
        "cores": psutil.cpu_count(logical=False) or psutil.cpu_count() or 0,
        "logical_cores": psutil.cpu_count(logical=True) or 0,
        "temperature": get_cpu_temperature(),
    }
