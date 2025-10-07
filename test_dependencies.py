#!/usr/bin/env python3
"""
Teste de Dependências - Sistema Betano Analyzer
"""

import sys
import subprocess

def test_import(module_name, package_name=None):
    """Testa se um módulo pode ser importado"""
    try:
        __import__(module_name)
        print(f"✅ {module_name} - OK")
        return True
    except ImportError as e:
        if package_name:
            print(f"❌ {module_name} - ERRO: {e}")
            print(f"   💡 Instale com: pip install {package_name}")
        else:
            print(f"❌ {module_name} - ERRO: {e}")
        return False

def main():
    print("🔍 TESTE DE DEPENDÊNCIAS - BETANO ANALYZER")
    print("=" * 50)
    
    # Módulos essenciais
    modules = [
        ("asyncio", None),
        ("logging", None),
        ("datetime", None),
        ("pathlib", None),
        ("os", None),
        ("json", None),
        ("pandas", "pandas"),
        ("numpy", "numpy"),
        ("playwright.async_api", "playwright"),
        ("telegram", "python-telegram-bot"),
        ("dotenv", "python-dotenv"),
        ("colorama", "colorama"),
        ("aiosqlite", "aiosqlite"),
    ]
    
    success_count = 0
    total_count = len(modules)
    
    for module_name, package_name in modules:
        if test_import(module_name, package_name):
            success_count += 1
    
    print("\n" + "=" * 50)
    print(f"📊 RESULTADO: {success_count}/{total_count} módulos funcionando")
    
    if success_count == total_count:
        print("🎉 TODAS AS DEPENDÊNCIAS ESTÃO OK!")
    else:
        print("⚠️  ALGUMAS DEPENDÊNCIAS ESTÃO FALTANDO")
        print("\n💡 SOLUÇÃO:")
        print("pip install -r requirements.txt")
        print("playwright install chromium")
    
    return success_count == total_count

if __name__ == "__main__":
    main()
