"""PC Digital Twin Flask application."""

import logging
from logging.handlers import RotatingFileHandler
from threading import Lock

from flask import Flask, jsonify, render_template
from flask_socketio import SocketIO

from config import HOST, LOG_DIR, PORT, UPDATE_INTERVAL_SECONDS
from monitor.battery import get_battery_status
from monitor.cpu import get_cpu_information
from monitor.disk import get_disk_usage
from monitor.gpu import get_gpu_usage
from monitor.memory import get_memory_usage
from monitor.network import get_network_speed
from monitor.processes import get_top_processes
from monitor.system import get_system_information

app = Flask(__name__)
app.config["SECRET_KEY"] = "pc-digital-twin-local-dashboard"
socketio = SocketIO(app, async_mode="eventlet", cors_allowed_origins="*")
_thread = None
_thread_lock = Lock()


def configure_logging() -> logging.Logger:
    """Configure rotating application logs in the project's logs directory."""
    LOG_DIR.mkdir(exist_ok=True)
    logger = logging.getLogger("pc_digital_twin")
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        handler = RotatingFileHandler(LOG_DIR / "digital_twin.log", maxBytes=1_000_000, backupCount=3, encoding="utf-8")
        handler.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(message)s"))
        logger.addHandler(handler)
    return logger


logger = configure_logging()


def collect_system_data() -> dict:
    """Collect all monitor results into the dashboard's JSON payload."""
    cpu = get_cpu_information()
    memory = get_memory_usage()
    payload = {"system": get_system_information(), "cpu": cpu, "memory": memory, "disk": get_disk_usage(), "network": get_network_speed(), "battery": get_battery_status(), "gpu": get_gpu_usage(), "processes": get_top_processes()}
    if cpu["usage"] > 90:
        logger.warning("High CPU usage: %.1f%%", cpu["usage"])
    if memory["usage"] > 90:
        logger.warning("High RAM usage: %.1f%%", memory["usage"])
    return payload


def background_monitor() -> None:
    """Emit fresh metrics to every connected browser once per second."""
    while True:
        try:
            socketio.emit("system_update", collect_system_data())
        except Exception:
            logger.exception("Unable to collect or emit system data")
        socketio.sleep(UPDATE_INTERVAL_SECONDS)


@app.route("/")
def index():
    """Render the live dashboard."""
    return render_template("index.html")


@app.route("/api/system")
def system_api():
    """Return a single current system-data snapshot as JSON."""
    try:
        return jsonify(collect_system_data())
    except Exception:
        logger.exception("API data collection failed")
        return jsonify({"error": "Unable to collect system information"}), 500


@socketio.on("connect")
def handle_connect():
    """Start monitoring once and send an immediate first snapshot."""
    global _thread
    logger.info("Client connected")
    with _thread_lock:
        if _thread is None:
            _thread = socketio.start_background_task(background_monitor)
    socketio.emit("system_update", collect_system_data())


@socketio.on("disconnect")
def handle_disconnect():
    """Record browser disconnects."""
    logger.info("Client disconnected")


if __name__ == "__main__":
    logger.info("PC Digital Twin server starting at http://localhost:%s", PORT)
    socketio.run(app, host=HOST, port=PORT, debug=False)
