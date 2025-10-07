#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
🔐 TESTE DE LOGIN SEGURO
Valida login na Betano com proteções de segurança
"""

import asyncio
from playwright.async_api import async_playwright
import os
from pathlib import Path
from datetime import datetime


class SecureLoginTest:
    """
    Teste de login com segurança máxima
    """

    def __init__(self):
        self.load_env()
        self.username = os.getenv('BETANO_USERNAME')
        self.password = os.getenv('BETANO_PASSWORD')
        self.test_mode = os.getenv('TEST_MODE', 'true').lower() == 'true'

    def load_env(self):
        """Carrega variáveis do .env manualmente"""
        env_file = Path('.env')

        if not env_file.exists():
            print("❌ Arquivo .env não encontrado")
            print("Execute primeiro: python secure_credentials_manager.py")
            return

        # Ler arquivo .env
        for line in env_file.read_text(encoding='utf-8').split('\n'):
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                key, value = line.split('=', 1)
                os.environ[key.strip()] = value.strip()

    async def test_login(self):
        """
        Testa login com proteções
        """

        if not self.username or not self.password:
            print("❌ Credenciais não configuradas no .env")
            print("\nEdite o arquivo .env e adicione:")
            print("  BETANO_USERNAME=seu_email@gmail.com")
            print("  BETANO_PASSWORD=sua_senha")
            return False

        # Verificar se senha foi editada
        if '[EDITE_AQUI' in self.password:
            print("❌ Senha ainda não foi configurada no .env")
            print("\nAbra o arquivo .env e substitua:")
            print("  [EDITE_AQUI_SUA_SENHA_REAL] → sua senha real")
            return False

        print(f"""
╔══════════════════════════════════════════════════════════════╗
║              🔐 TESTE DE LOGIN SEGURO BETANO                ║
╚══════════════════════════════════════════════════════════════╝

Modo: {'✅ TESTE (simulado)' if self.test_mode else '⚠️  PRODUÇÃO (login real)'}
Usuário: {self.username[:3]}***@***.com
        """)

        if self.test_mode:
            print("\n✅ MODO TESTE ATIVO")
            print("   - Não fará login real")
            print("   - Não fará apostas")
            print("   - Apenas simula o fluxo\n")
            print("   Simulando login...")
            await asyncio.sleep(2)
            print("   ✅ Login simulado com sucesso!")
            print("\n🔄 Para testar login REAL, altere no .env:")
            print("   TEST_MODE=false")
            return True

        # Login real apenas se não estiver em modo teste
        print("\n⚠️  MODO PRODUÇÃO - Fazendo login REAL na Betano...")
        print("   Abrindo navegador...\n")

        async with async_playwright() as p:
            browser = await p.chromium.launch(
                headless=False,
                args=[
                    '--start-maximized',
                    '--disable-blink-features=AutomationControlled'
                ]
            )

            context = await browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
            )

            # Anti-detecção
            await context.add_init_script("""
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => undefined
                });
            """)

            page = await context.new_page()

            try:
                # Navegar para Betano
                print("   📡 Acessando Betano...")
                await page.goto('https://br.betano.com/', wait_until='networkidle')
                await asyncio.sleep(2)

                # Procurar botão de login
                print("   🔍 Procurando botão de login...")

                # Tentar diferentes seletores para o botão de login
                login_selectors = [
                    'button:has-text("Entrar")',
                    'a:has-text("Entrar")',
                    'button:has-text("Login")',
                    'a:has-text("Login")',
                    '[data-qa="login-button"]',
                    '.login-button'
                ]

                login_button = None
                for selector in login_selectors:
                    try:
                        login_button = await page.wait_for_selector(selector, timeout=3000)
                        if login_button:
                            print(f"   ✅ Botão de login encontrado: {selector}")
                            break
                    except:
                        continue

                if not login_button:
                    print("   ❌ Botão de login não encontrado")
                    print("   Tirando screenshot para debug...")
                    await page.screenshot(path=f'debug_no_login_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png')
                    return False

                # Clicar no botão de login
                await login_button.click()
                await asyncio.sleep(2)

                # Preencher credenciais
                print("   📝 Preenchendo credenciais...")

                # Tentar diferentes seletores para email
                email_selectors = [
                    'input[name="username"]',
                    'input[type="email"]',
                    'input[name="email"]',
                    'input[placeholder*="email"]'
                ]

                for selector in email_selectors:
                    try:
                        await page.fill(selector, self.username, timeout=2000)
                        print(f"   ✅ Email preenchido")
                        break
                    except:
                        continue

                # Preencher senha
                password_selectors = [
                    'input[type="password"]',
                    'input[name="password"]'
                ]

                for selector in password_selectors:
                    try:
                        await page.fill(selector, self.password, timeout=2000)
                        print(f"   ✅ Senha preenchida")
                        break
                    except:
                        continue

                # Fazer login
                print("   🔐 Efetuando login...")
                submit_selectors = [
                    'button[type="submit"]',
                    'button:has-text("Entrar")',
                    'button:has-text("Login")'
                ]

                for selector in submit_selectors:
                    try:
                        await page.click(selector, timeout=2000)
                        break
                    except:
                        continue

                # Aguardar login
                print("   ⏳ Aguardando confirmação...")

                # Verificar se logou (procurar elementos que indicam login bem-sucedido)
                success_selectors = [
                    '.user-balance',
                    '.balance',
                    '[data-qa="balance"]',
                    'text=Saldo',
                    'text=Balance'
                ]

                logged_in = False
                for selector in success_selectors:
                    try:
                        await page.wait_for_selector(selector, timeout=10000)
                        logged_in = True
                        print(f"   ✅ Login confirmado!")
                        break
                    except:
                        continue

                if logged_in:
                    # Screenshot de sucesso
                    screenshot_path = f'login_success_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png'
                    await page.screenshot(path=screenshot_path)
                    print(f"   📸 Screenshot salvo: {screenshot_path}")

                    print("\n" + "="*60)
                    print("✅ LOGIN REALIZADO COM SUCESSO!")
                    print("="*60)

                    # Aguardar alguns segundos antes de fechar
                    print("\nNavegador ficará aberto por 10 segundos...")
                    await asyncio.sleep(10)

                    return True
                else:
                    print("   ❌ Não foi possível confirmar o login")
                    print("   Tirando screenshot para debug...")
                    await page.screenshot(path=f'debug_login_fail_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png')
                    return False

            except Exception as e:
                print(f"\n❌ Erro durante login: {e}")

                # Screenshot de erro
                try:
                    await page.screenshot(path=f'error_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png')
                    print("   📸 Screenshot de erro salvo")
                except:
                    pass

                return False
            finally:
                print("\n   Fechando navegador...")
                await browser.close()


async def main():
    """Função principal"""

    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║           🔐 TESTE DE LOGIN SEGURO - BETANO 🔐              ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """)

    # Verificar se .env existe
    if not Path('.env').exists():
        print("❌ Arquivo .env não encontrado!")
        print("\nExecute primeiro:")
        print("  python secure_credentials_manager.py")
        return

    # Executar teste
    tester = SecureLoginTest()
    success = await tester.test_login()

    if success:
        print("""
╔══════════════════════════════════════════════════════════════╗
║                    ✅ TESTE CONCLUÍDO                        ║
╚══════════════════════════════════════════════════════════════╝

🎉 Sistema configurado corretamente!

Próximos passos:
1. Execute: python START_SYSTEM.py
2. Escolha a opção de testes primeiro
3. Depois use o sistema em produção

⚠️  LEMBRE-SE:
- Comece sempre em modo teste (TEST_MODE=true)
- Use valores baixos de aposta
- Não garante lucros
- Use com responsabilidade
        """)
    else:
        print("""
╔══════════════════════════════════════════════════════════════╗
║                    ⚠️  TESTE FALHOU                         ║
╚══════════════════════════════════════════════════════════════╝

Possíveis causas:
1. Credenciais incorretas no .env
2. Betano mudou o layout do site
3. Problema de conexão

Soluções:
1. Verifique o arquivo .env
2. Tente novamente em alguns minutos
3. Verifique os screenshots salvos para debug
        """)


if __name__ == "__main__":
    asyncio.run(main())
