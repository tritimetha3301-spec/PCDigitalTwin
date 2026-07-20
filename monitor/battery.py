"""Battery monitoring helper."""

import psutil


def get_battery_status() -> dict:
    """Return battery state, or an unavailable marker for desktop computers."""
    battery = psutil.sensors_battery()
    if battery is None:
        return {"available": False, "percent": None, "plugged": None, "time_left": None}
    seconds = battery.secsleft
    time_left = None if seconds in (psutil.POWER_TIME_UNLIMITED, psutil.POWER_TIME_UNKNOWN) else seconds
    return {"available": True, "percent": round(battery.percent, 1), "plugged": battery.power_plugged, "time_left": time_left}
