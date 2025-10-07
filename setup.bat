@echo off
echo ==========================================
echo   SETUP BOT AUTOMATICO BETANO
echo ==========================================
echo.

echo [1/5] Instalando dependencias Python...
python -m pip install --upgrade pip
pip install -r requirements.txt

echo.
echo [2/5] Instalando Playwright...
python -m playwright install chromium

echo.
echo [3/5] Criando diretorios...
if not exist "data" mkdir data
if not exist "logs" mkdir logs
if not exist "config" mkdir config

echo.
echo [4/5] Configurando .env...
if not exist ".env" (
    copy .env.example .env
    echo Arquivo .env criado! EDITE com suas credenciais.
    notepad .env
) else (
    echo Arquivo .env ja existe.
)

echo.
echo [5/5] Testando instalacao...
python -c "import playwright; import pandas; print('Tudo OK!')"

echo.
echo ==========================================
echo   SETUP CONCLUIDO!
echo ==========================================
echo.
echo Proximos passos:
echo 1. Edite o arquivo .env com suas credenciais
echo 2. Execute: python bot_automatico.py
echo.
pause
