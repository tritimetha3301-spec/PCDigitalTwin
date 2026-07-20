# PC Digital Twin

A beginner-friendly, real-time digital twin of your computer. The Flask backend reads live hardware and operating-system information, then sends it to a polished browser dashboard over WebSockets every second.

## Features

- Live CPU, memory, disk, network, battery, GPU, uptime, and system information
- Four rolling Chart.js charts, each retaining the latest 60 samples
- Optional battery, temperature, and GPU data with safe fallbacks when unsupported
- Top 10 CPU process viewer and a JSON REST endpoint at `/api/system`
- Auto-reconnecting Socket.IO dashboard and rotating server logs
- High CPU/RAM warning logging above 90%

## Folder structure

```text
pc_digital_twin/
├── app.py                 # Flask and Socket.IO server
├── config.py              # App configuration
├── monitor/               # Independent data collection modules
├── templates/index.html   # Dashboard markup
├── static/css/style.css   # Responsive dark interface
├── static/js/             # Charts, rendering, and Socket.IO client
├── logs/                  # Created automatically; rotating server logs
└── requirements.txt
```

## Requirements

- Python 3.11 or newer
- A modern browser
- Windows, macOS, or Linux (some temperature/GPU fields depend on platform support)

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate       # Windows PowerShell
# source .venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
```

## Run the project

```bash
python app.py
```

Open [http://localhost:5000](http://localhost:5000) in a browser. Stop the server with `Ctrl+C`.

## API

`GET /api/system` returns the current complete system snapshot as JSON. This is useful for experimenting with other clients or integrations.

## Screenshots

Run the application and capture the dashboard in your browser; add images to this section as your project evolves.

## Future improvements

- Store history in SQLite and export a selected time range to CSV
- Monitor all disk partitions and network interfaces separately
- Add user-selectable themes and alert thresholds
- Add authenticated remote monitoring for a home network

## Notes

GPU data uses the optional `GPUtil` package and may be unavailable for some drivers or GPU vendors. Temperature readings are also operating-system dependent. The dashboard remains fully usable when these signals are not exposed.
