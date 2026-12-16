$ErrorActionPreference = "Stop"
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r application/requirements.txt
.\.venv\Scripts\python.exe application/app.py
