"""Process monitoring helper."""

import psutil


def get_top_processes(limit: int = 10) -> list[dict]:
    """Return the processes using the most CPU at this sampling instant."""
    processes = []
    for process in psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent"]):
        try:
            info = process.info
            processes.append({"pid": info["pid"], "name": info["name"] or "Unknown", "cpu": round(info["cpu_percent"] or 0, 1), "memory": round(info["memory_percent"] or 0, 1)})
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return sorted(processes, key=lambda item: item["cpu"], reverse=True)[:limit]
