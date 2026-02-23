# 📦 Como Compilar os Timers

## Pré-requisitos

1. **Python 3.7 ou superior** instalado
   - Baixe em: https://www.python.org/downloads/
   - ⚠️ **Importante**: Durante a instalação, marque a opção "Add Python to PATH"

2. **Verificar instalação**:
   ```bash
   python --version
   ```

## Método 1: Script Automatizado (Recomendado)

### Windows (PowerShell):
```powershell
.\compilar.ps1
```

### Windows (CMD):
```cmd
compilar.bat
```

## Método 2: Manual

1. **Instalar PyInstaller**:
   ```bash
   pip install pyinstaller
   ```

2. **Compilar versão linha de comando**:
   ```bash
   pyinstaller --onefile --console --name="TimerDesligamento" timer.py
   ```

3. **Compilar versão interface gráfica**:
   ```bash
   pyinstaller --onefile --windowed --name="TimerDesligamentoGUI" timer_gui.py
   ```

## Resultado

Os executáveis serão criados na pasta `dist/`:
- `TimerDesligamento.exe` - Versão terminal/console
- `TimerDesligamentoGUI.exe` - Versão com interface gráfica

## Opções do PyInstaller

- `--onefile`: Cria um único arquivo executável
- `--console`: Mostra console (para timer.py)
- `--windowed`: Sem console (para timer_gui.py)
- `--name`: Nome do executável

## Solução de Problemas

### Python não encontrado
- Reinstale o Python marcando "Add Python to PATH"
- Ou adicione manualmente ao PATH do sistema

### Erro ao instalar PyInstaller
```bash
python -m pip install --upgrade pip
python -m pip install pyinstaller
```

### Executável muito grande
Isso é normal - o PyInstaller inclui o Python e todas as dependências.

## Executar os .exe

Depois de compilar, você pode:
- Executar diretamente: `dist\TimerDesligamentoGUI.exe`
- Copiar para qualquer lugar do Windows
- Não precisa ter Python instalado no computador destino



