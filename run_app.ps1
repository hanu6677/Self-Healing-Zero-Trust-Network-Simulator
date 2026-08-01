Set-Location $PSScriptRoot
. .\.venv\Scripts\Activate.ps1

function Test-PortAvailable {
    param([int]$Port)

    $listener = $null
    try {
        $listener = [System.Net.Sockets.TcpListener]::new([System.Net.IPAddress]::Loopback, $Port)
        $listener.Start()
        return $true
    }
    catch {
        return $false
    }
    finally {
        if ($listener) {
            $listener.Stop()
        }
    }
}

$port = 8501
while (-not (Test-PortAvailable -Port $port)) {
    $port++
}

Write-Host "Starting ZeroGuard on http://127.0.0.1:$port"
python -m streamlit run app.py --server.headless true --server.address 127.0.0.1 --server.port $port
