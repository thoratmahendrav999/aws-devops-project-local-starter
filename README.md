# AWS DevOps CI/CD Project — Local Starter

This starter contains the first project component: a small Flask web application.
It runs locally and does not require an AWS account or paid cloud services.

## Requirements
- Windows 10/11 with Python 3 installed, or
- WSL2 Ubuntu with Python 3 and `python3-venv`

## Run on Windows PowerShell
1. Extract the ZIP file.
2. Open PowerShell in the extracted `aws-devops-project` folder.
3. Run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\scripts\run-local-windows.ps1
```

If the `py` command is unavailable, install Python from https://www.python.org/downloads/windows/
and enable "Add Python to PATH", then reopen PowerShell.

## Run on WSL2 Ubuntu
1. Extract/copy the folder into your Ubuntu home directory.
2. In Ubuntu, enter the project folder.
3. Run:

```bash
sudo apt update
sudo apt install -y python3 python3-venv
chmod +x scripts/run-local-ubuntu.sh
./scripts/run-local-ubuntu.sh
```

## Test in your browser
After the server starts, open:
- http://127.0.0.1:5000/
- http://127.0.0.1:5000/health
- http://127.0.0.1:5000/about

Keep the terminal open while testing. Press `Ctrl+C` to stop the server.

## Optional tests
In a second terminal, activate the environment and run:

Windows PowerShell:
```powershell
.\.venv\Scripts\Activate.ps1
pip install pytest
pytest
```

Ubuntu:
```bash
source .venv/bin/activate
pip install pytest
pytest
```

## Project scope
This ZIP is the local application starter only. Docker, Jenkins, Terraform and Kubernetes
will be added in later project tasks after this app runs successfully.
