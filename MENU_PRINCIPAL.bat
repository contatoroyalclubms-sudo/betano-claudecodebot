@echo off
chcp 65001 > nul
echo.
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                    BETANO ANALYZER - MENU PRINCIPAL                 ║
echo ║                        Sistema de Comandos                          ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.

:MENU
echo ┌──────────────────────────────────────────────────────────────────────┐
echo │                           OPÇÕES DISPONÍVEIS                        │
echo ├──────────────────────────────────────────────────────────────────────┤
echo │  1. 🔧 SETUP INICIAL (Instalar tudo - primeira vez)                │
echo │  2. 🔐 CONFIGURAR OAUTH GOOGLE (Login seguro)                       │
echo │  3. 🚀 EXECUTAR SISTEMA PRINCIPAL (OAuth)                           │
echo │  4. 🎯 ULTRA PRECISION BOT (Manual)                                 │
echo │  5. 📱 BOT TELEGRAM INTERATIVO                                      │
echo │  6. 🔍 TESTAR SISTEMA                                               │
echo │  7. 📊 ANÁLISE DE PADRÕES                                           │
echo │  8. 🛠️  RESOLUÇÃO DE PROBLEMAS                                       │
echo │  9. 📋 VER CONFIGURAÇÕES                                            │
echo │  0. ❌ SAIR                                                          │
echo └──────────────────────────────────────────────────────────────────────┘
echo.
set /p opcao="🎯 Escolha uma opção (0-9): "

if "%opcao%"=="1" goto SETUP
if "%opcao%"=="2" goto OAUTH
if "%opcao%"=="3" goto SISTEMA_PRINCIPAL
if "%opcao%"=="4" goto ULTRA_PRECISION
if "%opcao%"=="5" goto BOT_TELEGRAM
if "%opcao%"=="6" goto TESTAR
if "%opcao%"=="7" goto ANALISE
if "%opcao%"=="8" goto PROBLEMAS
if "%opcao%"=="9" goto CONFIGURACOES
if "%opcao%"=="0" goto SAIR

echo ❌ Opção inválida! Tente novamente.
timeout /t 2 > nul
goto MENU

:SETUP
echo.
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                         SETUP INICIAL                               ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.
echo 📋 Executando instalação completa...
echo.
echo [1/5] Verificando Python...
python --version
if errorlevel 1 (
    echo ❌ Python não encontrado! Instale o Python 3.8+ e tente novamente.
    pause
    goto MENU
)

echo.
echo [2/5] Atualizando pip...
python -m pip install --upgrade pip

echo.
echo [3/5] Instalando dependências Python...
pip install -r requirements.txt

echo.
echo [4/5] Instalando navegador Playwright...
playwright install chromium

echo.
echo [5/5] Testando instalação...
python test_dependencies.py

echo.
echo ✅ Setup concluído! Agora configure o OAuth (opção 2).
pause
goto MENU

:OAUTH
echo.
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                    CONFIGURAR OAUTH GOOGLE                          ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.
echo 🔐 Iniciando configuração OAuth segura...
echo.
echo ⚠️  IMPORTANTE:
echo    - Você digitará a senha do Google manualmente
echo    - Siga todas as instruções na tela
echo    - Configure 2FA se solicitado
echo.
pause
python google_login_setup.py
echo.
echo ✅ OAuth configurado! Agora execute o sistema (opção 3).
pause
goto MENU

:SISTEMA_PRINCIPAL
echo.
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                     SISTEMA PRINCIPAL (OAUTH)                       ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.
echo 🚀 Iniciando sistema principal com OAuth...
echo.
echo 💡 Para parar o sistema: Pressione Ctrl+C
echo.
python main_oauth.py
pause
goto MENU

:ULTRA_PRECISION
echo.
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                      ULTRA PRECISION BOT                            ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.
echo 🎯 Iniciando bot de ultra precisão (modo manual)...
echo.
echo 📋 Características:
echo    - Apostas fixas de R$ 25,00
echo    - 100%% de confluência necessária
echo    - Você decide quando apostar
echo.
pause
python ultra_precision_bot.py
pause
goto MENU

:BOT_TELEGRAM
echo.
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                     BOT TELEGRAM INTERATIVO                         ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.
echo 📱 Iniciando bot interativo do Telegram...
echo.
echo 📋 Configure primeiro:
echo    - TELEGRAM_BOT_TOKEN no arquivo .env
echo    - TELEGRAM_CHAT_ID no arquivo .env
echo.
pause
python telegram_bot_interativo.py
pause
goto MENU

:TESTAR
echo.
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                         TESTAR SISTEMA                              ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.
echo 🔍 Executando testes do sistema...
echo.

echo [1/4] Testando dependências...
python test_dependencies.py

echo.
echo [2/4] Verificando sistema...
python check_system.py

echo.
echo [3/4] Testando login seguro...
python test_secure_login.py

echo.
echo [4/4] Executando todos os testes...
python run_all_tests.py

echo.
echo ✅ Testes concluídos!
pause
goto MENU

:ANALISE
echo.
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                      ANÁLISE DE PADRÕES                             ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.
echo 📊 Escolha o tipo de análise:
echo.
echo 1. 📈 Análise Geral (analyze_betano.py)
echo 2. 🛣️  Big Road Analyzer
echo 3. 🎰 Evolution Gaming Patterns
echo 4. 🔄 Sistema de Confluência
echo 5. 📊 Backtesting
echo 6. 🔙 Voltar ao menu
echo.
set /p analise="Escolha (1-6): "

if "%analise%"=="1" python analyze_betano.py
if "%analise%"=="2" python big_road_analyzer.py
if "%analise%"=="3" python evolution_patterns.py
if "%analise%"=="4" python confluence_system.py
if "%analise%"=="5" python backtesting.py
if "%analise%"=="6" goto MENU

pause
goto MENU

:PROBLEMAS
echo.
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                    RESOLUÇÃO DE PROBLEMAS                           ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.
echo 🛠️ Escolha a solução:
echo.
echo 1. 🔄 Reinstalar dependências
echo 2. 🔐 Reconfigurar OAuth
echo 3. 🧹 Limpar cache do navegador
echo 4. 📋 Ver logs do sistema
echo 5. 📝 Ver configurações atuais
echo 6. 💾 Fazer backup das configurações
echo 7. 🔙 Voltar ao menu
echo.
set /p problema="Escolha (1-7): "

if "%problema%"=="1" (
    echo 🔄 Reinstalando dependências...
    pip install -r requirements.txt --force-reinstall
    playwright install chromium
    echo ✅ Dependências reinstaladas!
)

if "%problema%"=="2" (
    echo 🔐 Reconfigurando OAuth...
    rmdir /s /q browser_data 2>nul
    del session_data.json 2>nul
    python google_login_setup.py
)

if "%problema%"=="3" (
    echo 🧹 Limpando cache...
    rmdir /s /q browser_data 2>nul
    rmdir /s /q __pycache__ 2>nul
    del *.pyc 2>nul
    echo ✅ Cache limpo!
)

if "%problema%"=="4" (
    echo 📋 Últimos logs:
    if exist "logs\betano_analyzer.log" (
        powershell "Get-Content 'logs\betano_analyzer.log' -Tail 20"
    ) else (
        echo ❌ Arquivo de log não encontrado.
    )
)

if "%problema%"=="5" (
    echo 📝 Configurações atuais:
    echo.
    echo === ARQUIVO .ENV ===
    type .env 2>nul || echo ❌ Arquivo .env não encontrado
    echo.
    echo === CONFIGURAÇÕES PRINCIPAIS ===
    type config\settings.py | findstr "BANKROLL\|BET\|CONFIDENCE" 2>nul
)

if "%problema%"=="6" (
    echo 💾 Criando backup...
    set timestamp=%date:~-4,4%%date:~-10,2%%date:~-7,2%_%time:~0,2%%time:~3,2%
    set timestamp=%timestamp: =0%
    copy .env .env.backup_%timestamp% 2>nul
    copy config\settings.py config\settings.backup_%timestamp% 2>nul
    echo ✅ Backup criado com timestamp: %timestamp%
)

if "%problema%"=="7" goto MENU

pause
goto MENU

:CONFIGURACOES
echo.
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                       CONFIGURAÇÕES ATUAIS                          ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.

echo 📋 VALORES DE APOSTA:
echo ═══════════════════════════════════════════════════════════════════════
type config\settings.py | findstr /C:"INITIAL" /C:"BET_PERCENT" /C:"STOP_LOSS" /C:"TAKE_PROFIT" 2>nul

echo.
echo 📱 TELEGRAM:
echo ═══════════════════════════════════════════════════════════════════════
type .env | findstr "TELEGRAM" 2>nul || echo ❌ Configuração Telegram não encontrada

echo.
echo 🔐 OAUTH:
echo ═══════════════════════════════════════════════════════════════════════
type .env | findstr /C:"LOGIN_METHOD" /C:"GOOGLE_EMAIL" 2>nul || echo ❌ Configuração OAuth não encontrada

echo.
echo 📊 ULTRA PRECISION:
echo ═══════════════════════════════════════════════════════════════════════
type ultra_precision_bot.py | findstr "bet_amount" 2>nul

echo.
echo 📁 ARQUIVOS EXISTENTES:
echo ═══════════════════════════════════════════════════════════════════════
echo 🗂️ Configurações:
if exist ".env" (echo ✅ .env) else (echo ❌ .env)
if exist "config\settings.py" (echo ✅ settings.py) else (echo ❌ settings.py)
echo.
echo 🗂️ OAuth:
if exist "session_data.json" (echo ✅ session_data.json) else (echo ❌ session_data.json)
if exist "browser_data" (echo ✅ browser_data/) else (echo ❌ browser_data/)
echo.
echo 🗂️ Logs:
if exist "logs" (echo ✅ logs/) else (echo ❌ logs/)

pause
goto MENU

:SAIR
echo.
echo 👋 Obrigado por usar o Betano Analyzer!
echo 💡 Para executar rapidamente: python main_oauth.py
echo.
timeout /t 3
exit /b

:ERROR
echo ❌ Erro inesperado! Verifique o arquivo de log.
pause
goto MENU
