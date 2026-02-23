@echo off
echo ========================================
echo   Compilando Timer de Desligamento
echo ========================================
echo.

REM Verificar se Python esta instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERRO: Python nao encontrado!
    echo Por favor, instale o Python de https://www.python.org/
    pause
    exit /b 1
)

echo [1/4] Instalando PyInstaller...
python -m pip install --upgrade pip
python -m pip install pyinstaller

echo.
echo [2/4] Compilando timer.py (versao linha de comando)...
python -m PyInstaller --onefile --console --name="TimerDesligamento" --icon=NONE timer.py

echo.
echo [3/4] Compilando timer_gui.py (versao interface grafica)...
python -m PyInstaller --onefile --windowed --name="TimerDesligamentoGUI" --icon=NONE timer_gui.py

echo.
echo [4/4] Limpando arquivos temporarios...
if exist build rmdir /s /q build
if exist __pycache__ rmdir /s /q __pycache__

echo.
echo ========================================
echo   Compilacao concluida!
echo ========================================
echo.
echo Executaveis criados em:
echo   - dist\TimerDesligamento.exe
echo   - dist\TimerDesligamentoGUI.exe
echo.
pause



