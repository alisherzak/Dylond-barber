@echo off
setlocal
cd /d "%~dp0"

set "PORT=8000"
set "PAGE=Dylans%%20Moda%%20Barbers.html"

echo.
echo Starting Dylan phone preview...
echo.

powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$port=%PORT%; $root=$pwd.Path; $existing=Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue | Select-Object -First 1; if(-not $existing){ Start-Process python -ArgumentList '-m','http.server',$port,'--bind','0.0.0.0' -WorkingDirectory $root | Out-Null; Start-Sleep -Seconds 2; $existing=Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue | Select-Object -First 1 }; $allIps=Get-NetIPAddress -AddressFamily IPv4 -ErrorAction SilentlyContinue | Where-Object { $_.IPAddress -notlike '127.*' -and $_.IPAddress -notlike '169.254.*' -and $_.InterfaceAlias -notmatch 'vEthernet|Loopback|Bluetooth|WSL' }; $preferred=$allIps | Where-Object { $_.InterfaceAlias -match 'Wi-Fi|WiFi|Wireless' -or $_.IPAddress -like '192.168.*' -or $_.IPAddress -like '10.*' -or $_.IPAddress -like '172.16.*' -or $_.IPAddress -like '172.17.*' -or $_.IPAddress -like '172.18.*' -or $_.IPAddress -like '172.19.*' -or $_.IPAddress -like '172.2*.*' -or $_.IPAddress -like '172.30.*' -or $_.IPAddress -like '172.31.*' } | Select-Object -First 1; $ip=if($preferred){$preferred.IPAddress}else{($allIps | Select-Object -ExpandProperty IPAddress -First 1)}; if(-not $existing){ Write-Host 'Could not start preview server on port' $port -ForegroundColor Red; exit 1 }; Write-Host ('Preview folder: ' + $root) -ForegroundColor DarkGray; Write-Host ('Server running on port ' + $port) -ForegroundColor Green; if($ip){ Write-Host ''; Write-Host 'Open this on your phone while on the same Wi-Fi:' -ForegroundColor Yellow; Write-Host ('http://' + $ip + ':' + $port + '/' + '%PAGE%') -ForegroundColor Cyan } else { Write-Host ''; Write-Host 'Server is running, but no Wi-Fi IP was detected. Connect to Wi-Fi and run again.' -ForegroundColor Yellow }"

echo.
echo Keep this window open if you want to see the preview details again.
echo You can close it after the server has started.
echo.
pause
