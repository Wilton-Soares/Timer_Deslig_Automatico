Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Compilando Timer de Desligamento" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verificar se Python está instalado
try {
    $pythonVersion = python --version 2>&1
    Write-Host "Python encontrado: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "ERRO: Python não encontrado!" -ForegroundColor Red
    Write-Host "Por favor, instale o Python de https://www.python.org/" -ForegroundColor Yellow
    pause
    exit 1
}

Write-Host ""
Write-Host "[1/4] Instalando PyInstaller..." -ForegroundColor Yellow
python -m pip install --upgrade pip --quiet
python -m pip install pyinstaller --quiet

Write-Host ""
Write-Host "[2/4] Compilando timer.py (versão linha de comando)..." -ForegroundColor Yellow
python -m PyInstaller --onefile --console --name="TimerDesligamento" --icon=NONE timer.py --quiet --noconfirm

Write-Host ""
Write-Host "[3/4] Compilando timer_gui.py (versão interface gráfica)..." -ForegroundColor Yellow
python -m PyInstaller --onefile --windowed --name="TimerDesligamentoGUI" --icon=NONE timer_gui.py --quiet --noconfirm

Write-Host ""
Write-Host "[4/4] Limpando arquivos temporários..." -ForegroundColor Yellow
if (Test-Path "build") { Remove-Item -Recurse -Force "build" }
if (Test-Path "__pycache__") { Remove-Item -Recurse -Force "__pycache__" }

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "  Compilação concluída!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Executáveis criados em:" -ForegroundColor Cyan
Write-Host "  - dist\TimerDesligamento.exe" -ForegroundColor White
Write-Host "  - dist\TimerDesligamentoGUI.exe" -ForegroundColor White
Write-Host ""
pause



