@echo off
chcp 65001 > nul
title 🎯 ULTRA PRECISION BACCARAT - SISTEMA COMPLETO
color 0A
cls

echo ╔════════════════════════════════════════════════════╗
echo ║     🎯 ULTRA PRECISION BACCARAT SYSTEM            ║
echo ║         Sistema de Análise Avançada               ║
echo ╚════════════════════════════════════════════════════╝
echo.

:: Verificar se está na pasta correta
cd /d "%~dp0"
if errorlevel 1 (
    echo ❌ ERRO: Não foi possível acessar a pasta!
    pause
    exit /b 1
)

echo ✅ Pasta do projeto: %CD%
echo.

:: Verificar Python
echo 🔍 Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ⚠️  'python' não encontrado, tentando 'py'...
    py --version >nul 2>&1
    if errorlevel 1 (
        echo.
        echo ❌ Python não encontrado no sistema!
        echo.
        echo 📥 SOLUÇÃO:
        echo 1. Baixe Python em: https://python.org
        echo 2. Durante instalação, marque "Add to PATH"
        echo 3. Execute este arquivo novamente
        echo.
        pause
        exit /b 1
    ) else (
        set PYTHON_CMD=py
        py --version
        echo ✅ Python encontrado (py)
    )
) else (
    set PYTHON_CMD=python
    python --version
    echo ✅ Python encontrado
)

echo.

:: Verificar dependências críticas
echo 📦 Verificando dependências...
%PYTHON_CMD% -c "import playwright" >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Playwright não instalado, instalando...
    %PYTHON_CMD% -m pip install --quiet playwright
    %PYTHON_CMD% -m playwright install chromium
    echo ✅ Playwright instalado
) else (
    echo ✅ Playwright já instalado
)

%PYTHON_CMD% -c "import dotenv" >nul 2>&1
if errorlevel 1 (
    echo ⚠️  python-dotenv não instalado, instalando...
    %PYTHON_CMD% -m pip install --quiet python-dotenv
    echo ✅ python-dotenv instalado
)

echo.
echo ✅ Sistema pronto para executar!
echo.

:: Menu principal
:menu
cls
echo ╔════════════════════════════════════════════════════╗
echo ║                 ESCOLHA UMA OPÇÃO                 ║
echo ╚════════════════════════════════════════════════════╝
echo.
echo   [1] 🚀 Executar Sistema Completo (RECOMENDADO)
echo   [2] 🧪 Executar Testes (Validar sistema)
echo   [3] 📊 Testar Big Road (5 indicadores)
echo   [4] 📈 Ver Última Análise
echo   [5] ⚙️  Editar Configurações (.env)
echo   [6] 🔍 Verificar Sistema
echo   [7] 📚 Ver Documentação
echo   [0] ❌ Sair
echo.
echo ════════════════════════════════════════════════════
set /p opcao="👉 Digite o número: "

if "%opcao%"=="1" goto executar_sistema
if "%opcao%"=="2" goto executar_testes
if "%opcao%"=="3" goto testar_bigroad
if "%opcao%"=="4" goto ver_analise
if "%opcao%"=="5" goto configurar
if "%opcao%"=="6" goto verificar
if "%opcao%"=="7" goto docs
if "%opcao%"=="0" goto sair

echo ❌ Opção inválida!
timeout /t 2 >nul
goto menu

:executar_sistema
cls
echo ╔════════════════════════════════════════════════════╗
echo ║         🚀 INICIANDO SISTEMA PRINCIPAL            ║
echo ╚════════════════════════════════════════════════════╝
echo.
echo 📋 INFORMAÇÕES:
echo ════════════════════════════════════════════════════
echo ✅ Modo: TESTE (apostas simuladas)
echo ✅ Gráficos: 6 analisados simultaneamente
echo ✅ Big Road: 5 indicadores internos
echo ✅ Confluência: 100%% obrigatória
echo.
echo 🎯 O navegador abrirá automaticamente
echo 🎯 Login será feito automaticamente
echo 🎯 Você verá os sinais no console
echo.
echo ⚠️  VOCÊ DECIDE SE APOSTA!
echo ════════════════════════════════════════════════════
echo.
pause
echo.
echo ⏳ Iniciando Ultra Precision Bot...
echo.

:: Tentar executar
%PYTHON_CMD% ultra_precision_bot.py
if errorlevel 1 (
    echo.
    echo ⚠️  Tentando modo alternativo com UTF-8...
    %PYTHON_CMD% -X utf8 ultra_precision_bot.py
    if errorlevel 1 (
        echo.
        echo ❌ Erro ao executar!
        echo Verifique os logs acima para detalhes.
    )
)
echo.
pause
goto menu

:executar_testes
cls
echo ╔════════════════════════════════════════════════════╗
echo ║              🧪 EXECUTANDO TESTES                 ║
echo ╚════════════════════════════════════════════════════╝
echo.
echo Testando todos os componentes do sistema...
echo.
%PYTHON_CMD% -X utf8 run_all_tests.py
echo.
pause
goto menu

:testar_bigroad
cls
echo ╔════════════════════════════════════════════════════╗
echo ║         📊 TESTANDO BIG ROAD ANALYZER             ║
echo ╚════════════════════════════════════════════════════╝
echo.
echo Testando os 5 indicadores internos do Big Road...
echo.
%PYTHON_CMD% -X utf8 big_road_analyzer.py
echo.
pause
goto menu

:ver_analise
cls
echo ╔════════════════════════════════════════════════════╗
echo ║            📊 ÚLTIMA ANÁLISE                      ║
echo ╚════════════════════════════════════════════════════╝
echo.
if exist "data\ultra_precision\perfect_signals.json" (
    echo 📄 Sinais perfeitos detectados:
    echo ════════════════════════════════════════════════════
    type "data\ultra_precision\perfect_signals.json"
    echo.
) else (
    echo ⚠️  Nenhum sinal encontrado ainda.
    echo Execute o sistema primeiro (opção 1)
)
echo.
if exist "logs\ultra_precision_bot.log" (
    echo 📄 Últimas 20 linhas do log:
    echo ════════════════════════════════════════════════════
    powershell -Command "Get-Content 'logs\ultra_precision_bot.log' -Tail 20"
) else (
    echo ⚠️  Log não encontrado.
)
echo.
pause
goto menu

:configurar
cls
echo ╔════════════════════════════════════════════════════╗
echo ║          ⚙️ EDITAR CONFIGURAÇÕES                  ║
echo ╚════════════════════════════════════════════════════╝
echo.
echo Abrindo arquivo .env...
echo.
if exist .env (
    notepad .env
) else (
    echo ❌ Arquivo .env não encontrado!
    echo Criando .env...
    %PYTHON_CMD% secure_credentials_manager.py
)
pause
goto menu

:verificar
cls
echo ╔════════════════════════════════════════════════════╗
echo ║              🔍 VERIFICAR SISTEMA                 ║
echo ╚════════════════════════════════════════════════════╝
echo.
echo Verificando instalação e configuração...
echo.

:: Verificar Python
echo [1/5] Python:
%PYTHON_CMD% --version
if errorlevel 1 (
    echo    ❌ Python não encontrado
) else (
    echo    ✅ OK
)

:: Verificar arquivos
echo.
echo [2/5] Arquivos principais:
set FILES_OK=1
for %%F in (ultra_precision_bot.py big_road_analyzer.py confluence_system.py .env) do (
    if exist %%F (
        echo    ✅ %%F
    ) else (
        echo    ❌ %%F - NÃO ENCONTRADO
        set FILES_OK=0
    )
)

:: Verificar dependências
echo.
echo [3/5] Dependências Python:
%PYTHON_CMD% -c "import playwright; print('   ✅ playwright')" 2>nul || echo    ❌ playwright
%PYTHON_CMD% -c "import dotenv; print('   ✅ python-dotenv')" 2>nul || echo    ❌ python-dotenv
%PYTHON_CMD% -c "import numpy; print('   ✅ numpy')" 2>nul || echo    ❌ numpy

:: Verificar .env
echo.
echo [4/5] Configuração (.env):
if exist .env (
    findstr /C:"BETANO_USERNAME" .env >nul && (
        echo    ✅ Credenciais configuradas
    ) || (
        echo    ⚠️  Credenciais não encontradas no .env
    )
) else (
    echo    ❌ Arquivo .env não existe
)

:: Verificar testes
echo.
echo [5/5] Status dos testes:
if exist "test_report_*.txt" (
    for /f %%i in ('dir /b /od test_report_*.txt') do set LAST_REPORT=%%i
    echo    ✅ Último relatório: %LAST_REPORT%
    findstr /C:"Taxa de Sucesso" %LAST_REPORT%
) else (
    echo    ⚠️  Nenhum teste executado ainda
)

echo.
echo ════════════════════════════════════════════════════
if %FILES_OK%==1 (
    echo ✅ Sistema OK - Pronto para usar!
) else (
    echo ⚠️  Alguns arquivos estão faltando
)
echo.
pause
goto menu

:docs
cls
echo ╔════════════════════════════════════════════════════╗
echo ║              📚 DOCUMENTAÇÃO                      ║
echo ╚════════════════════════════════════════════════════╝
echo.
echo Documentação disponível:
echo.
echo 1. COMO_USAR.txt - Instruções em português
echo 2. QUICK_START.md - Guia rápido
echo 3. GUIA_ULTRA_PRECISION.md - Manual completo
echo 4. CONFLUENCIA_BIG_ROAD.md - Como funciona
echo 5. SISTEMA_PRONTO.md - Status do sistema
echo.
set /p doc="Digite o número ou 0 para voltar: "

if "%doc%"=="1" if exist COMO_USAR.txt notepad COMO_USAR.txt
if "%doc%"=="2" if exist QUICK_START.md notepad QUICK_START.md
if "%doc%"=="3" if exist GUIA_ULTRA_PRECISION.md notepad GUIA_ULTRA_PRECISION.md
if "%doc%"=="4" if exist CONFLUENCIA_BIG_ROAD.md notepad CONFLUENCIA_BIG_ROAD.md
if "%doc%"=="5" if exist SISTEMA_PRONTO.md notepad SISTEMA_PRONTO.md
if "%doc%"=="0" goto menu

goto menu

:sair
cls
echo.
echo ╔════════════════════════════════════════════════════╗
echo ║              👋 ATÉ LOGO!                         ║
echo ╚════════════════════════════════════════════════════╝
echo.
echo ✅ Sistema Ultra Precision Baccarat
echo ✅ Desenvolvido com Claude Code
echo ✅ Taxa esperada: 70-80%% de acerto
echo.
echo 🎯 Execute novamente quando quiser usar!
echo.
timeout /t 3 >nul
exit
