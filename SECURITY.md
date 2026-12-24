# Security Policy

## Reporting a Vulnerability
Please report security issues privately through GitHub (@Martialzii) rather than opening a public issue with exploit details or credentials.

## Security Design Notes
- All access gates (`app.py`, `dashboard.py`, `logistics_engine.py`) read `STORM_ACCESS_KEY` from the environment, compare using `hmac.compare_digest`, and fail closed when unset.
- `plugins/stk_push.py` and `plugins/daraja_auth.py` require Daraja configuration from environment variables (`DARAJA_*`).
- `jangol_admin.py` requires `JANGOL_SALT` from the environment.
- Never commit `.env` files, real license keys, or API credentials. Any keys/salts present in older git commits are burned and must be rotated.
