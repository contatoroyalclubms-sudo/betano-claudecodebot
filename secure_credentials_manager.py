#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
🔐 GERENCIADOR SEGURO DE CREDENCIAIS
Configura o sistema com segurança máxima
"""

import os
from pathlib import Path
from datetime import datetime
import sys


class SecureCredentialsManager:
    """
    Gerenciador seguro de credenciais
    """

    def __init__(self):
        self.env_file = Path('.env')
        self.backup_file = Path('.env.backup')

    def create_secure_env(self):
        """
        Cria arquivo .env com segurança máxima
        """

        # Criar backup se existir
        if self.env_file.exists():
            backup_content = self.env_file.read_text(encoding='utf-8')
            self.backup_file.write_text(backup_content, encoding='utf-8')
            print(f"✅ Backup criado: {self.backup_file}")

        # Configuração segura
        env_content = f"""# ⚠️ ARQUIVO CONFIDENCIAL - NÃO COMPARTILHE
# Criado em: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
# Sistema: Ultra Precision Baccarat

# ===================================
# CREDENCIAIS BETANO
# ===================================
BETANO_USERNAME=Marciosakatajunior@gmail.com
BETANO_PASSWORD=[EDITE_AQUI_SUA_SENHA_REAL]

# ===================================
# TELEGRAM
# ===================================
TELEGRAM_BOT_TOKEN=[COLE_AQUI_O_TOKEN_DO_BOTFATHER]
TELEGRAM_CHAT_ID=67992475102
TELEGRAM_PHONE=67992475102

# ===================================
# CONFIGURAÇÕES DE SEGURANÇA
# ===================================
# SEMPRE começar em modo teste
TEST_MODE=true
DEMO_MODE=true
DRY_RUN=true

# Não fazer apostas reais até validar
REAL_BETS_ENABLED=false

# ===================================
# CONFIGURAÇÕES DO SISTEMA
# ===================================
# Só sinalizar com 100% de confluência
CONFIDENCE_THRESHOLD=1.0
MIN_CONFLUENCE=1.0

# Gestão de banca conservadora
INITIAL_BANKROLL=100.00
BET_AMOUNT=5.00
MAX_BET_PERCENTAGE=0.05
STOP_LOSS_PERCENTAGE=0.20

# Cooldown entre análises (segundos)
COOLDOWN_SECONDS=30

# ===================================
# EVOLUTION GAMING
# ===================================
EVOLUTION_TABLE=Baccarat A
EVOLUTION_PROVIDER=Evolution Gaming
EVOLUTION_URL=https://www.betano.com/casino/live/baccarat-a/

# ===================================
# MODO DE OPERAÇÃO
# ===================================
DEBUG_MODE=false
HEADLESS_BROWSER=false
STEALTH_MODE=true
AUTO_LOGIN=false
SAVE_SCREENSHOTS=true

# ===================================
# LIMITES DE SEGURANÇA
# ===================================
MAX_DAILY_LOSS=50.00
MAX_DAILY_BETS=20
MAX_CONSECUTIVE_LOSSES=3
EMERGENCY_STOP=true

# ===================================
# DIRETÓRIOS
# ===================================
DATA_DIR=data/ultra_precision
SCREENSHOTS_DIR=data/evolution_screenshots
LOGS_DIR=logs
REPORTS_DIR=data/ultra_precision/relatorios
"""

        # Salvar com encoding UTF-8
        self.env_file.write_text(env_content, encoding='utf-8')

        # Definir permissões (apenas leitura do proprietário no Linux/Mac)
        if os.name != 'nt':  # Se não for Windows
            os.chmod(self.env_file, 0o600)

        print("✅ Arquivo .env criado com segurança")
        print("⚠️  IMPORTANTE: Edite manualmente para adicionar a senha e token do Telegram")

    def validate_credentials(self):
        """
        Valida se as credenciais estão configuradas
        """
        if not self.env_file.exists():
            print("❌ Arquivo .env não existe")
            return False

        # Ler .env
        env_content = self.env_file.read_text(encoding='utf-8')

        print("\n🔍 Validando configurações:")
        print("="*50)

        # Validar campos obrigatórios
        required = {
            'BETANO_USERNAME': None,
            'BETANO_PASSWORD': None,
            'CONFIDENCE_THRESHOLD': None,
            'TEST_MODE': None,
            'TELEGRAM_BOT_TOKEN': None
        }

        all_valid = True
        for line in env_content.split('\n'):
            if '=' in line and not line.strip().startswith('#'):
                key, value = line.split('=', 1)
                key = key.strip()
                value = value.strip()

                if key in required:
                    required[key] = value

        # Verificar cada campo
        for key, value in required.items():
            if value and value not in ['[EDITE_AQUI_SUA_SENHA_REAL]', '[COLE_AQUI_O_TOKEN_DO_BOTFATHER]', '']:
                if 'PASSWORD' in key or 'TOKEN' in key:
                    print(f"✅ {key}: {'*' * 8}")
                else:
                    print(f"✅ {key}: {value}")
            else:
                print(f"❌ {key}: NÃO CONFIGURADO")
                all_valid = False

        print("="*50)

        # Avisos de segurança
        test_mode = required.get('TEST_MODE', 'true')
        if test_mode == 'true':
            print("\n✅ MODO TESTE ATIVO - Apostas reais desabilitadas")
        else:
            print("\n⚠️  MODO PRODUÇÃO - Apostas reais habilitadas!")

        return all_valid

    def create_gitignore(self):
        """
        Cria .gitignore para proteger arquivos sensíveis
        """
        gitignore = Path('.gitignore')

        gitignore_content = """# ⚠️ Credenciais - NUNCA fazer commit
.env
.env.backup
*.log
credentials.json
secrets/
*.key

# Screenshots
screenshots/
*.png
*.jpg

# Dados sensíveis
data/
reports/
*.json

# Python
__pycache__/
*.pyc
*.pyo
.pytest_cache/

# IDE
.vscode/
.idea/
*.swp

# Sistema
.DS_Store
Thumbs.db
"""

        gitignore.write_text(gitignore_content, encoding='utf-8')
        print("✅ .gitignore criado para proteger credenciais")

    def show_telegram_instructions(self):
        """
        Mostra instruções para configurar o Telegram
        """
        print("""
╔══════════════════════════════════════════════════════════════╗
║           📱 INSTRUÇÕES PARA CONFIGURAR TELEGRAM            ║
╚══════════════════════════════════════════════════════════════╝

1️⃣  Abra o Telegram no seu celular

2️⃣  Busque por: @BotFather

3️⃣  Envie o comando: /newbot

4️⃣  Escolha um nome: Baccarat Precision Bot

5️⃣  Escolha um username: baccarat_precision_bot_[SEU_NUMERO]

6️⃣  COPIE o TOKEN fornecido (exemplo: 123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11)

7️⃣  Abra o arquivo .env e cole o TOKEN em TELEGRAM_BOT_TOKEN

8️⃣  Envie uma mensagem qualquer para o seu bot

9️⃣  O sistema detectará automaticamente seu chat_id quando rodar

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

IMPORTANTE:
✅ Guarde o TOKEN em segurança
✅ Nunca compartilhe o TOKEN
✅ Mantenha o chat com o bot privado
""")


def main():
    """Função principal"""

    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║       🔐 CONFIGURAÇÃO SEGURA DE CREDENCIAIS 🔐              ║
║          Sistema Ultra Precision Baccarat                    ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """)

    manager = SecureCredentialsManager()

    # 1. Criar .env
    print("\n1️⃣  Criando arquivo .env...")
    manager.create_secure_env()

    # 2. Criar .gitignore
    print("\n2️⃣  Criando .gitignore...")
    manager.create_gitignore()

    # 3. Mostrar instruções Telegram
    print("\n3️⃣  Configuração do Telegram:")
    manager.show_telegram_instructions()

    # 4. Avisos de segurança
    print("""
╔══════════════════════════════════════════════════════════════╗
║                  ⚠️  AVISOS DE SEGURANÇA                    ║
╚══════════════════════════════════════════════════════════════╝

🔴 AÇÃO MANUAL NECESSÁRIA:

1. Abra o arquivo .env com um editor de texto
2. Substitua [EDITE_AQUI_SUA_SENHA_REAL] pela sua senha da Betano
3. Substitua [COLE_AQUI_O_TOKEN_DO_BOTFATHER] pelo token do Telegram
4. NUNCA compartilhe este arquivo .env com ninguém
5. NUNCA faça commit do .env no Git

🟡 RECOMENDAÇÕES DE SEGURANÇA:

✅ Mude sua senha da Betano periodicamente
✅ Use senhas fortes e únicas
✅ Ative autenticação de dois fatores (2FA) na Betano
✅ Mantenha TEST_MODE=true até validar o sistema
✅ Comece com valores baixos de aposta

🟢 PRÓXIMOS PASSOS:

1. Editar o arquivo .env com suas credenciais
2. Executar: python test_secure_login.py
3. Executar: python START_SYSTEM.py

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️  LEMBRETE IMPORTANTE:

Este sistema é para ANÁLISE e ESTUDO de padrões.
NÃO garante lucros e envolve riscos.
Use com responsabilidade e dentro das suas possibilidades.

Nunca aposte mais do que pode perder.
""")

    # 5. Validar (sem falhar se não estiver configurado ainda)
    print("\n5️⃣  Validação Inicial:")
    print("="*50)
    if manager.validate_credentials():
        print("\n✅ Sistema configurado com sucesso!")
        print("\n🚀 Execute: python START_SYSTEM.py")
    else:
        print("\n⚠️  Complete a configuração manual do .env")
        print(f"\n📝 Arquivo criado em: {manager.env_file.absolute()}")


if __name__ == "__main__":
    main()
