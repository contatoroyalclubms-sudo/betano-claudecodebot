@echo off
chcp 65001 > nul
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                    BETANO BOT - SETUP GITHUB                        ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.

REM Navegar para o diretório correto
cd /d "%~dp0"

echo 📂 Diretório atual: %CD%
echo.

echo 🔧 Configurando Git...
git init
git config user.name "contatoroyalclubms-sudo"
git config user.email "contato.royalclubms@gmail.com"

echo.
echo 🗂️ Adicionando arquivos ao Git (respeitando .gitignore)...
git add .

echo.
echo 📝 Criando commit inicial...
git commit -m "feat: Initial commit - Betano Claude Code Bot v1.0

🎯 Sistema completo de análise de padrões para Baccarat
🔐 Login OAuth Google seguro (sem senhas no código)  
📊 Detecção automática de padrões avançados
📱 Integração com Telegram para alertas
🎮 Interface interativa com menus
🛡️ Gestão de risco integrada

Características principais:
- Sistema OAuth com Google (máxima segurança)
- Ultra Precision Bot (modo manual)
- Múltiplos sistemas de execução  
- Documentação completa
- Menu interativo (.bat)
- Resolução automática de problemas

Padrões detectados:
- Streak Reversal (reversão de sequências)
- ZigZag Patterns (alternâncias)
- Statistical Rebalance (reequilíbrio)
- Double Patterns (padrões PP-BB)

Desenvolvido com Claude AI 🤖"

echo.
echo 🌟 Criando branch bot-v1...
git checkout -b bot-v1

echo.
echo 🔗 Configurando repositório remoto...
git remote add origin https://github.com/contatoroyalclubms-sudo/betano-claudecodebot.git

echo.
echo 🚀 Enviando para GitHub...
echo ⚠️  Você precisará fazer login no GitHub quando solicitado.
echo.
git push -u origin bot-v1

echo.
if %errorlevel% equ 0 (
    echo ✅ SUCESSO! Projeto enviado para GitHub com sucesso!
    echo.
    echo 🔗 URL do repositório:
    echo    https://github.com/contatoroyalclubms-sudo/betano-claudecodebot
    echo.
    echo 🌟 Branch criada: bot-v1
    echo 📂 Arquivos enviados com segurança (dados sensíveis ignorados)
) else (
    echo ❌ Erro no upload! Verifique suas credenciais do GitHub.
    echo.
    echo 💡 Possíveis soluções:
    echo    1. Configure suas credenciais: git config --global user.name "seu_usuario"
    echo    2. Use token de acesso pessoal em vez de senha
    echo    3. Verifique se o repositório existe no GitHub
)

echo.
echo 📋 Próximos passos:
echo    1. Acesse: https://github.com/contatoroyalclubms-sudo/betano-claudecodebot
echo    2. Verifique se todos os arquivos foram enviados
echo    3. Crie um Pull Request se necessário
echo.
pause
