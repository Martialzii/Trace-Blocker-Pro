# Trace-Blocker-Pro

Prototype toolkit of Streamlit apps and Python scripts (Trace Blocker engine, port watcher, ledger, tracker,
Daraja sandbox STK push, license-key generator). Status: early prototype, not production-ready.

## Setup
```
pip install -r requirements.txt
streamlit run app.py
```

## Configuration (environment variables, never commit values)
| Variable | Used by | Purpose |
|---|---|---|
| `JANGOL_SALT` | `jangol_admin.py` | Secret salt for license-key generation |

Daraja values in `plugins/` are Safaricom public sandbox test values. Use environment variables for any
production credentials.

## Layout
- `app.py`, `dashboard.py`, `run_app.py`: Streamlit entry points
- `main_launcher.py`: console menu launching the tools
- `jangol_*.py`: ledger, scanner, tracker, finance, license-key generator
- `plugins/`: Daraja authentication, STK push, income agent

## License
Not yet chosen. Until a LICENSE file is added, all rights are reserved by the owner.