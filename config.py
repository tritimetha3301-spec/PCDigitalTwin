"""Application configuration values."""

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"
HOST = "0.0.0.0"
PORT = 5000
UPDATE_INTERVAL_SECONDS = 1
CHART_HISTORY_LENGTH = 60
