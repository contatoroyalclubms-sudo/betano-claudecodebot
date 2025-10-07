@echo off
chcp 65001 > nul
title BETANO ANALYZER - INICIALIZAÇÃO RÁPIDA

echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                    BETANO ANALYZER - INÍCIO RÁPIDO                  ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.

REM Navegar para o diretório correto
cd /d "%~dp0"

echo 📂 Diretório atual: %CD%
echo.

REM Verificar arquivos essenciais
echo 🔍 Verificando arquivos essenciais...
if not exist "main_oauth.py" (
    echo ❌ Arquivo main_oauth.py não encontrado!
    echo 💡 Certifique-se de estar no diretório correto.
    pause
    exit /b 1
)

if not exist "requirements.txt" (
    echo ❌ Arquivo requirements.txt não encontrado!
    pause
    exit /b 1
)

echo ✅ Arquivos essenciais encontrados.
echo.

REM Verificar Python
echo 🐍 Verificando Python...
python --version > nul 2>&1
if errorlevel 1 (
    echo ❌ Python não encontrado!
    echo 💡 Instale Python 3.8+ de https://python.org
    pause
    exit /b 1
)

for /f "tokens=2" %%a in ('python --version 2^>^&1') do set PYTHON_VERSION=%%a
echo ✅ Python %PYTHON_VERSION% encontrado.
echo.

REM Menu de opções rápidas
echo ⚡ OPÇÕES DE INICIALIZAÇÃO RÁPIDA:
echo ═══════════════════════════════════════════════════════════════════════
echo.
echo 1. 🚀 EXECUTAR SISTEMA OAUTH (Recomendado)
echo 2. 🔧 EXECUTAR SISTEMA CORRIGIDO (Alternativo)
echo 3. 🎯 ULTRA PRECISION BOT (Manual)
echo 4. 🔐 CONFIGURAR OAUTH (Primeira vez)
echo 5. 📱 BOT TELEGRAM
echo 6. 🛠️  MENU COMPLETO
echo 7. ❌ SAIR
echo.
set /p escolha="Escolha uma opção (1-7): "

if "%escolha%"=="1" goto OAUTH_SYSTEM
if "%escolha%"=="2" goto FIXED_SYSTEM  
if "%escolha%"=="3" goto ULTRA_PRECISION
if "%escolha%"=="4" goto SETUP_OAUTH
if "%escolha%"=="5" goto TELEGRAM_BOT
if "%escolha%"=="6" goto MENU_COMPLETO
if "%escolha%"=="7" goto SAIR

echo ❌ Opção inválida!
timeout /t 2 > nul
goto :eof

:OAUTH_SYSTEM
echo.
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                     EXECUTANDO SISTEMA OAUTH                        ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.
echo 🔐 Verificando configuração OAuth...

if not exist "session_data.json" (
    echo ⚠️  Sessão OAuth não encontrada!
    echo 💡 Execute primeiro a configuração OAuth.
    set /p config="Deseja configurar agora? (s/n): "
    if /i "%config%"=="s" goto SETUP_OAUTH
    goto :eof
)

echo ✅ Sessão OAuth encontrada.
echo 🚀 Iniciando sistema principal...
echo.
echo 💡 Para parar: Pressione Ctrl+C
echo ═══════════════════════════════════════════════════════════════════════
echo.
python main_oauth.py
goto :eof

:FIXED_SYSTEM
echo.
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                    EXECUTANDO SISTEMA CORRIGIDO                     ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.
echo 🔧 Iniciando sistema alternativo (sem OAuth)...
echo.
echo 💡 Para parar: Pressione Ctrl+C
echo ═══════════════════════════════════════════════════════════════════════
echo.
python main_fixed.py
goto :eof

:ULTRA_PRECISION
echo.
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                      ULTRA PRECISION BOT                            ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.
echo 🎯 Características do Ultra Precision:
echo    • Apostas fixas de R$ 25,00
echo    • Confluência de 100%% necessária
echo    • Controle manual (você decide)
echo    • Máxima precisão
echo.
echo 🚀 Iniciando Ultra Precision Bot...
echo ═══════════════════════════════════════════════════════════════════════
echo.
python ultra_precision_bot.py
goto :eof

:SETUP_OAUTH
echo.
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                      CONFIGURAR OAUTH GOOGLE                        ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.
echo 🔐 Configuração OAuth (método seguro):
echo.
echo ✅ Vantagens:
echo    • Nenhuma senha armazenada no código
echo    • Suporte completo ao 2FA do Google
echo    • Login automático nas próximas execuções
echo    • Máxima segurança
echo.
echo ⚠️  Durante o processo:
echo    • Você digitará a senha manualmente
echo    • Siga todas as instruções na tela
echo    • Complete 2FA se solicitado
echo.
set /p confirma="Deseja continuar com a configuração? (s/n): "
if /i not "%confirma%"=="s" goto :eof

echo.
echo 🚀 Iniciando configurador OAuth...
echo ═══════════════════════════════════════════════════════════════════════
python google_login_setup.py

echo.
echo ✅ Configuração concluída!
set /p executa="Deseja executar o sistema agora? (s/n): "
if /i "%executa%"=="s" goto OAUTH_SYSTEM
goto :eof

:TELEGRAM_BOT
echo.
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                     BOT TELEGRAM INTERATIVO                         ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.
echo 📱 Verificando configuração do Telegram...

findstr "TELEGRAM_BOT_TOKEN" .env > nul 2>&1
if errorlevel 1 (
    echo ❌ Configuração Telegram não encontrada no .env
    echo 💡 Configure primeiro o Telegram no arquivo .env
    pause
    goto :eof
)

echo ✅ Configuração encontrada.
echo 🚀 Iniciando bot interativo...
echo ═══════════════════════════════════════════════════════════════════════
python telegram_bot_interativo.py
goto :eof

:MENU_COMPLETO
echo.
echo 🛠️ Abrindo menu completo...
call MENU_PRINCIPAL.bat
goto :eof

:SAIR
echo.
echo 👋 Até logo!
echo 💡 Para usar novamente, execute: INICIAR_RAPIDO.bat
timeout /t 2 > nul
exit /b

REM Tratamento de erro
:ERROR
echo.
echo ❌ Erro durante a execução!
echo 💡 Tente usar o menu completo para diagnóstico.
pause
exit /b 1
