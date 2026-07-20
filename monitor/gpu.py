"""Optional GPU monitoring helper."""


def get_gpu_usage() -> dict:
    """Return the first GPU's metrics, gracefully handling unsupported systems."""
    try:
        import GPUtil  # Optional dependency.

        gpus = GPUtil.getGPUs()
        if gpus:
            gpu = gpus[0]
            return {"available": True, "name": gpu.name, "usage": round(gpu.load * 100, 1), "memory_usage": round(gpu.memoryUtil * 100, 1), "temperature": gpu.temperature}
    except (ImportError, OSError, RuntimeError):
        pass
    return {"available": False, "name": None, "usage": None, "memory_usage": None, "temperature": None}
