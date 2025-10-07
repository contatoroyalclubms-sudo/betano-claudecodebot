@echo off
chcp 65001
echo ================================
echo INSTALANDO DEPENDENCIAS DO BETANO ANALYZER
echo ================================

echo.
echo [1/4] Verificando Python...
python --version
if %errorlevel% neq 0 (
    echo ERRO: Python nao encontrado!
    echo Instale o Python 3.8+ e tente novamente
    pause
    exit /b 1
)

echo.
echo [2/4] Instalando bibliotecas Python...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo.
echo [3/4] Instalando navegador Playwright...
python -m playwright install chromium

echo.
echo [4/4] Criando diretorios necessarios...
if not exist "logs" mkdir logs
if not exist "data\analysis" mkdir data\analysis
if not exist "data\evolution_screenshots" mkdir data\evolution_screenshots
if not exist "data\ultra_precision" mkdir data\ultra_precision

echo.
echo ================================
echo INSTALACAO CONCLUIDA!
echo ================================
echo.
echo PROXIMO PASSO:
echo 1. Configure seu bot do Telegram no arquivo .env
echo 2. Execute: python main_fixed.py
echo.
pause
