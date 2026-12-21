# Trace-Blocker-Pro cleanup. Run from INSIDE the repo folder (full_TraceBlocker).
# Works on a new branch, shows what it will delete, and asks before doing it.
$ErrorActionPreference = "Stop"
if (-not (Test-Path .git)) { throw "Run this inside the Trace-Blocker-Pro folder (the one containing .git)." }

git checkout main
git pull
git checkout -b cleanup-repo

$junk = git -c core.quotepath=off ls-files | Where-Object {
    $_ -like ".dotnet/*" -or $_ -like "Desktop/*" -or $_ -like "build/*" -or
    $_ -eq "STORM_DEPLOY.py" -or $_ -eq "trace_log.txt" -or
    $_ -like "Set-Content*" -or $_ -like "import *" -or $_ -like "if st.*"
}
Write-Host "`nThese $($junk.Count) tracked files will be removed from the repo:`n"
$junk | ForEach-Object { Write-Host "  $_" }
$answer = Read-Host "`nRemove them? (y/n)"
if ($answer -ne "y") { Write-Host "Cancelled. Nothing changed except the new branch."; return }
$junk | ForEach-Object { git rm -q -- "$_" }

function Write-Utf8NoBom($path, $text) {
    [System.IO.File]::WriteAllText((Join-Path (Get-Location) $path), $text, (New-Object System.Text.UTF8Encoding($false)))
}

Write-Utf8NoBom ".gitignore" @'
# secrets and local config
.env
*.key
license.key

# python
__pycache__/
*.pyc
.venv/
venv/

# build output and logs
build/
dist/
*.spec
*.log
trace_log.txt

# local tooling
.dotnet/
'@

Write-Utf8NoBom "requirements.txt" @'
streamlit
pandas
numpy
matplotlib
requests
python-dotenv
'@

Write-Utf8NoBom "README.md" @'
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
'@

git add -A
git commit -m "Remove accidental files; add .gitignore, requirements.txt, README"
git push -u origin cleanup-repo
Write-Host "`nDone. Open the pull request link above, check the diff, then merge."
