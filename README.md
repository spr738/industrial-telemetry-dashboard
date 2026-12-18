# Industrial Telemetry Dashboard

A local dashboard for simulated temperature and vibration readings, with a bounded history and a review flag.

## Run

Requires Python 3.10+ with no external packages.

```bash
python -m telemetry.server
python -m unittest discover -s tests -v
```

Open http://127.0.0.1:8001. The `/api/history` endpoint returns the latest 120 readings. Use `--port 8002` to change the port.

## Design

A background producer creates a sample each second. A lock protects the bounded history while the HTTP server serves dashboard requests. The browser polls for updates and draws the trends on canvas.

## Limitations

All readings are synthetic. Thresholds are illustrative and the dashboard is not an equipment protection system. History is held in memory and resets on restart.
