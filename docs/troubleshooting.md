# Troubleshooting

## Virtual Environment Activation Is Blocked

PowerShell execution policy can block `.venv` activation. Use:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Port 8000 Is Already In Use

Run Uvicorn on another port:

```powershell
uvicorn policy_navigator.main:app --reload --port 8001
```


## Python Uses a Locked Temp Directory

On some Windows or OneDrive setups, `venv`, `ensurepip`, or `pip install` can fail with `PermissionError` under `AppData\Local\Temp`. Retry from a terminal with permission to write that directory, or clear stale `pip-*` temporary folders before installing again.

## Compose Validation Is Not Available

Phase 0 does not include `compose.yaml` or `compose.dev.yaml`. Use local Python commands for verification until the Docker Compose runtime is introduced.

## Alembic Migration Is Not Available

Phase 0 fixes the database contract but does not implement SQLAlchemy models, Alembic configuration, or migrations. Migration verification starts in the phase that adds those files.
