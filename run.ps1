# ZeroGuard — Quick Launch Script
# Double-click this file in PowerShell or run: .\run.ps1

Write-Host "Starting ZeroGuard..." -ForegroundColor Cyan
Write-Host "Open your browser at: http://127.0.0.1:8503" -ForegroundColor Green

Set-Location $PSScriptRoot
.\.venv\Scripts\streamlit.exe run app.py
