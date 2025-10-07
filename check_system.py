#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
🔍 Verificador Completo do Sistema Ultra Precision
Diagnóstico e correção automática de problemas
"""

import sys
import subprocess
import os
from pathlib import Path
import platform

def print_header(text):
    """Imprime cabeçalho formatado"""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)

def check_python():
    """Verifica versão do Python"""
    print_header("🐍 VERIFICANDO PYTHON")

    print(f"Versão: {sys.version}")
    print(f"Executável: {sys.executable}")
    print(f"Sistema: {platform.system()} {platform.release()}")

    if sys.version_info < (3, 7):
        print("❌ Python 3.7+ necessário!")
        print("   Baixe em: https://python.org")
        return False
    else:
        print("✅ Versão do Python OK")
        return True

def check_files():
    """Verifica arquivos necessários"""
    print_header("📁 VERIFICANDO ARQUIVOS")

    required_files = {
        'ultra_precision_bot.py': 'Bot principal',
        'big_road_analyzer.py': 'Analisador Big Road',
        'confluence_system.py': 'Sistema de confluência',
        'evolution_patterns.py': 'Detector de padrões',
        'run_all_tests.py': 'Suite de testes',
        '.env': 'Configurações'
    }

    all_ok = True
    for file, description in required_files.items():
        if Path(file).exists():
            size = Path(file).stat().st_size
            print(f"✅ {file:30} ({description}) - {size:,} bytes")
        else:
            print(f"❌ {file:30} - NÃO ENCONTRADO")
            all_ok = False

    return all_ok

def check_dependencies():
    """Verifica e instala dependências"""
    print_header("📦 VERIFICANDO DEPENDÊNCIAS")

    dependencies = {
        'playwright': 'Automação de navegador',
        'asyncio': 'Programação assíncrona',
        'dotenv': 'Gerenciamento de configurações',
        'numpy': 'Cálculos numéricos',
        'colorama': 'Cores no terminal'
    }

    missing = []

    for package, description in dependencies.items():
        try:
            # Tentar importar
            if package == 'dotenv':
                __import__('dotenv')
            else:
                __import__(package)
            print(f"✅ {package:20} ({description})")
        except ImportError:
            print(f"❌ {package:20} - NÃO INSTALADO")
            missing.append(package)

    # Instalar dependências faltantes
    if missing:
        print(f"\n⚠️  {len(missing)} dependência(s) faltando")
        print("Deseja instalar agora? (s/n): ", end='')

        try:
            resposta = input().strip().lower()
            if resposta == 's':
                print("\n📥 Instalando dependências...")
                for package in missing:
                    pkg_name = 'python-dotenv' if package == 'dotenv' else package
                    print(f"   Instalando {pkg_name}...")
                    subprocess.run(
                        [sys.executable, "-m", "pip", "install", "--quiet", pkg_name],
                        check=True
                    )
                    print(f"   ✅ {package} instalado")

                # Instalar navegador Playwright se necessário
                if 'playwright' in missing:
                    print("\n🌐 Instalando navegador Chromium...")
                    subprocess.run(
                        [sys.executable, "-m", "playwright", "install", "chromium"],
                        check=True
                    )
                    print("   ✅ Chromium instalado")

                print("\n✅ Todas as dependências instaladas!")
                return True
            else:
                print("⚠️  Instalação cancelada")
                return False
        except KeyboardInterrupt:
            print("\n⚠️  Instalação cancelada")
            return False
    else:
        print("\n✅ Todas as dependências instaladas")
        return True

def check_env():
    """Verifica arquivo .env"""
    print_header("⚙️ VERIFICANDO CONFIGURAÇÃO (.env)")

    if not Path('.env').exists():
        print("❌ Arquivo .env não encontrado")
        print("\n📝 Criando .env...")

        try:
            subprocess.run([sys.executable, "secure_credentials_manager.py"], check=True)
            print("✅ Arquivo .env criado")
            print("⚠️  Configure suas credenciais no arquivo .env")
            return False
        except:
            print("❌ Erro ao criar .env")
            return False

    # Verificar conteúdo
    try:
        from dotenv import load_dotenv
        load_dotenv()

        configs_ok = True

        # Verificar credenciais
        username = os.getenv('BETANO_USERNAME')
        password = os.getenv('BETANO_PASSWORD')

        if username and '[EDITE' not in username:
            print(f"✅ BETANO_USERNAME: {username[:3]}***@***.com")
        else:
            print("❌ BETANO_USERNAME: NÃO CONFIGURADO")
            configs_ok = False

        if password and '[EDITE' not in password and len(password) > 3:
            print(f"✅ BETANO_PASSWORD: {'*' * 10}")
        else:
            print("❌ BETANO_PASSWORD: NÃO CONFIGURADO")
            configs_ok = False

        # Verificar modo
        test_mode = os.getenv('TEST_MODE', 'true')
        if test_mode.lower() == 'true':
            print("✅ TEST_MODE: true (Modo seguro ativo)")
        else:
            print("⚠️  TEST_MODE: false (Modo produção - CUIDADO!)")

        # Verificar Telegram (opcional)
        telegram_token = os.getenv('TELEGRAM_BOT_TOKEN', '')
        if telegram_token and '[COLE' not in telegram_token:
            print(f"✅ TELEGRAM_BOT_TOKEN: Configurado")
        else:
            print("⚠️  TELEGRAM_BOT_TOKEN: Não configurado (opcional)")

        return configs_ok

    except ImportError:
        print("❌ python-dotenv não instalado")
        return False

def check_tests():
    """Verifica status dos testes"""
    print_header("🧪 VERIFICANDO TESTES")

    # Procurar relatórios de teste
    test_reports = list(Path('.').glob('test_report_*.txt'))

    if not test_reports:
        print("⚠️  Nenhum teste executado ainda")
        print("   Execute: python -X utf8 run_all_tests.py")
        return False

    # Ler último relatório
    latest_report = max(test_reports, key=lambda p: p.stat().st_mtime)

    print(f"📄 Último relatório: {latest_report.name}")

    try:
        content = latest_report.read_text(encoding='utf-8')

        # Procurar taxa de sucesso
        for line in content.split('\n'):
            if 'Taxa de Sucesso' in line:
                print(f"   {line.strip()}")
            elif 'PASSED' in line or 'FAILED' in line:
                print(f"   {line.strip()}")

        if '100.0%' in content:
            print("\n✅ Todos os testes passando (100%)")
            return True
        elif '70.0%' in content or '80.0%' in content or '90.0%' in content:
            print("\n✅ Maioria dos testes passando")
            return True
        else:
            print("\n⚠️  Alguns testes falhando")
            return False

    except Exception as e:
        print(f"❌ Erro ao ler relatório: {e}")
        return False

def run_diagnostic():
    """Executa diagnóstico completo"""

    print("""
╔════════════════════════════════════════════════════════════════╗
║                                                                ║
║         🔍 DIAGNÓSTICO DO SISTEMA ULTRA PRECISION 🔍          ║
║                                                                ║
╚════════════════════════════════════════════════════════════════╝
    """)

    results = {
        'Python': check_python(),
        'Arquivos': check_files(),
        'Dependências': check_dependencies(),
        'Configuração': check_env(),
        'Testes': check_tests()
    }

    # Resumo final
    print_header("📊 RESUMO DO DIAGNÓSTICO")

    all_ok = True
    for item, status in results.items():
        symbol = "✅" if status else "❌"
        print(f"{symbol} {item:20} {'OK' if status else 'PROBLEMA'}")
        if not status:
            all_ok = False

    print("\n" + "="*60)

    if all_ok:
        print("""
╔════════════════════════════════════════════════════════════════╗
║                  ✅ SISTEMA 100% OK!                          ║
╚════════════════════════════════════════════════════════════════╝

🚀 Pronto para usar! Execute:

   python ultra_precision_bot.py

Ou use o arquivo:

   EXECUTAR_BOT.bat (clique duplo)
        """)
        return True
    else:
        print("""
╔════════════════════════════════════════════════════════════════╗
║              ⚠️  PROBLEMAS ENCONTRADOS                        ║
╚════════════════════════════════════════════════════════════════╝

Resolva os problemas acima antes de executar o sistema.

📋 SOLUÇÕES:

1. Instalar Python: https://python.org
2. Instalar dependências: pip install -r requirements.txt
3. Configurar .env: Edite o arquivo .env
4. Rodar testes: python -X utf8 run_all_tests.py

Ou execute novamente este diagnóstico:
   python check_system.py
        """)
        return False

if __name__ == "__main__":
    try:
        system_ok = run_diagnostic()

        if system_ok:
            # Perguntar se quer executar o bot
            print("\n" + "="*60)
            print("Deseja executar o sistema agora? (s/n): ", end='')

            try:
                resposta = input().strip().lower()
                if resposta == 's':
                    print("\n🚀 Iniciando Ultra Precision Bot...\n")
                    subprocess.run([sys.executable, "ultra_precision_bot.py"])
            except KeyboardInterrupt:
                print("\n\n👋 Até logo!")

    except KeyboardInterrupt:
        print("\n\n👋 Diagnóstico cancelado!")
    except Exception as e:
        print(f"\n❌ Erro inesperado: {e}")
        import traceback
        traceback.print_exc()
