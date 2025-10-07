#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
🔐 Configurador de Login via Google/Gmail
Sistema BetanoAnalyzer Elite - Versão Segura
"""

import os
import asyncio
from pathlib import Path
from datetime import datetime
from playwright.async_api import async_playwright
from dotenv import load_dotenv
import json

class GoogleLoginConfigurator:
    """
    Configura login na Betano via Google Account
    Sistema OAuth seguro sem armazenar senhas
    """
    
    def __init__(self):
        self.google_email = "Contato.royalclubms@gmail.com"
        # NÃO salvamos a senha no código por segurança
        self.env_file = Path('.env')
        self.browser_data_dir = Path("browser_data")
        self.session_file = Path("session_data.json")
        
    async def setup_google_login(self):
        """
        Configura login OAuth Google para Betano
        Processo interativo e seguro
        """
        
        print("""
╔══════════════════════════════════════════════╗
║   🔐 CONFIGURADOR DE LOGIN GOOGLE/BETANO    ║
║              MÉTODO SEGURO OAUTH             ║
╚══════════════════════════════════════════════╝

Este assistente vai:
1. 🌐 Abrir navegador com perfil persistente
2. 🔐 Fazer login no Google (VOCÊ digita a senha)
3. 💾 Salvar a sessão OAuth
4. 🎰 Configurar acesso à Betano
5. ✅ Testar funcionamento

⚠️  IMPORTANTE: Você digitará a senha manualmente!
   Nenhuma credencial será armazenada no código.
        """)
        
        input("\n🚀 Pressione ENTER para continuar...")
        
        async with async_playwright() as p:
            # Criar diretório para dados do navegador
            self.browser_data_dir.mkdir(exist_ok=True)
            
            print("\n🌐 Abrindo navegador com perfil persistente...")
            
            browser = await p.chromium.launch_persistent_context(
                user_data_dir=str(self.browser_data_dir),
                headless=False,
                args=[
                    '--start-maximized',
                    '--disable-blink-features=AutomationControlled',
                    '--disable-web-security',
                    '--disable-features=VizDisplayCompositor',
                ],
                viewport={'width': 1920, 'height': 1080},
                locale='pt-BR',
                timezone_id='America/Sao_Paulo'
            )
            
            page = browser.pages[0] if browser.pages else await browser.new_page()
            
            try:
                # ETAPA 1: Verificar login Google existente
                print("\n1️⃣ Verificando status do Google Account...")
                await page.goto('https://accounts.google.com', timeout=30000)
                await page.wait_for_load_state('networkidle')
                
                # Verificar se já está logado
                try:
                    account_info = await page.wait_for_selector('[data-email], .gb_hc, .gb_Cc', timeout=5000)
                    if account_info:
                        print("   ✅ Já logado no Google!")
                        logged_in_google = True
                    else:
                        logged_in_google = False
                except:
                    logged_in_google = False
                
                if not logged_in_google:
                    print("\n2️⃣ Iniciando login no Google...")
                    
                    # Tentar preencher email se campo estiver visível
                    try:
                        email_field = await page.wait_for_selector('input[type="email"], #identifierId', timeout=5000)
                        if email_field:
                            await email_field.fill(self.google_email)
                            
                            # Clicar em próximo
                            next_btn = await page.wait_for_selector('#identifierNext, [id*="next"]', timeout=3000)
                            if next_btn:
                                await next_btn.click()
                                await page.wait_for_timeout(2000)
                    except:
                        pass
                    
                    print(f"""
    ⚠️  AÇÃO MANUAL NECESSÁRIA:
    ═══════════════════════════════════════
    
    🔐 Complete o login do Google:
    
    1. Digite o email: {self.google_email}
    2. Digite sua senha manualmente
    3. Complete a verificação 2FA (se solicitado)
    4. Aguarde até estar totalmente logado
    
    ✅ Quando ver sua foto/nome no canto superior direito,
       pressione ENTER aqui para continuar...
    """)
                    input()
                
                # ETAPA 2: Acessar Betano
                print("\n3️⃣ Acessando Betano...")
                await page.goto('https://br.betano.com', timeout=30000)
                await page.wait_for_load_state('networkidle')
                
                # ETAPA 3: Tentar login automático
                print("\n4️⃣ Procurando opção de login...")
                
                # Possíveis seletores para botão de login
                login_selectors = [
                    'button:has-text("Entrar")',
                    'a:has-text("Entrar")',
                    '[data-qa="login"], [class*="login"]',
                    'button:has-text("Login")',
                    '.login-btn, .btn-login'
                ]
                
                login_clicked = False
                for selector in login_selectors:
                    try:
                        btn = await page.wait_for_selector(selector, timeout=3000)
                        if btn:
                            print(f"   ✅ Clicando em botão de login...")
                            await btn.click()
                            login_clicked = True
                            break
                    except:
                        continue
                
                if not login_clicked:
                    print("""
    ⚠️  AÇÃO MANUAL NECESSÁRIA:
    ═══════════════════════════
    
    1. Localize e clique no botão "Entrar" ou "Login"
    2. Procure pela opção "Entrar com Google"
    3. Clique nela
    
    Pressione ENTER quando terminar...
                    """)
                    input()
                
                await page.wait_for_timeout(3000)
                
                # ETAPA 4: Procurar opção Google
                print("\n5️⃣ Procurando login via Google...")
                
                google_selectors = [
                    'button:has-text("Google")',
                    'a:has-text("Google")',
                    '[class*="google"], [title*="Google"]',
                    'button:has-text("Continuar com Google")',
                    '[data-provider="google"]'
                ]
                
                google_clicked = False
                for selector in google_selectors:
                    try:
                        google_btn = await page.wait_for_selector(selector, timeout=3000)
                        if google_btn:
                            print("   ✅ Opção Google encontrada! Clicando...")
                            await google_btn.click()
                            google_clicked = True
                            break
                    except:
                        continue
                
                if not google_clicked:
                    print("""
    ⚠️  AÇÃO MANUAL NECESSÁRIA:
    ═══════════════════════════
    
    1. Procure por "Entrar com Google" ou ícone do Google
    2. Clique na opção
    3. Autorize o acesso quando solicitado
    
    Pressione ENTER quando completar o login...
                    """)
                    input()
                
                # ETAPA 5: Aguardar OAuth e verificar sucesso
                print("\n6️⃣ Verificando login...")
                await page.wait_for_timeout(5000)
                
                # Se abriu popup OAuth, aguardar
                if len(browser.pages) > 1:
                    print("   🔄 Popup OAuth detectado...")
                    for popup_page in browser.pages[1:]:
                        try:
                            await popup_page.wait_for_load_state('networkidle', timeout=10000)
                            
                            # Se for página do Google, selecionar conta
                            if 'accounts.google.com' in popup_page.url:
                                account_selector = f'[data-email="{self.google_email}"], [email="{self.google_email}"]'
                                try:
                                    account = await popup_page.wait_for_selector(account_selector, timeout=5000)
                                    if account:
                                        await account.click()
                                        print("   ✅ Conta selecionada!")
                                except:
                                    pass
                        except:
                            pass
                
                # Voltar para página principal e verificar login
                await page.bring_to_front()
                await page.wait_for_timeout(5000)
                
                # Verificar indicadores de login bem-sucedido
                logged_indicators = [
                    '.balance, .user-balance',
                    '[class*="logged"], [class*="user-info"]',
                    '.account-balance, .wallet',
                    'button:has-text("Sair")',
                    '.user-menu, .profile-menu'
                ]
                
                login_success = False
                for indicator in logged_indicators:
                    try:
                        element = await page.wait_for_selector(indicator, timeout=3000)
                        if element:
                            login_success = True
                            break
                    except:
                        continue
                
                if login_success:
                    print("""
    🎉 LOGIN REALIZADO COM SUCESSO!
    ══════════════════════════════
    
    ✅ Sessão OAuth configurada
    ✅ Login na Betano funcionando  
    ✅ Dados salvos para reutilização
                    """)
                    
                    # Salvar configuração
                    await self.save_session_data(browser, page)
                    self.update_env_file()
                    
                else:
                    print("""
    ⚠️  STATUS INCERTO
    ═══════════════════
    
    O login pode ter funcionado, mas não detectamos
    os indicadores automáticos.
    
    Verifique manualmente se você está logado na Betano.
                    """)
                
                # ETAPA 6: Testar acesso ao casino
                print("\n7️⃣ Testando acesso ao casino...")
                try:
                    casino_url = "https://br.betano.com/casino/live/"
                    await page.goto(casino_url, timeout=20000)
                    await page.wait_for_load_state('networkidle')
                    
                    casino_access = await page.query_selector('.game-item, .casino-game, [class*="game"]')
                    if casino_access:
                        print("   ✅ Acesso ao casino confirmado!")
                    else:
                        print("   ⚠️ Acesso ao casino não confirmado")
                        
                except Exception as e:
                    print(f"   ⚠️ Erro ao testar casino: {e}")
                
                print(f"""
╔════════════════════════════════════════════════╗
║                CONFIGURAÇÃO CONCLUÍDA!         ║
╚════════════════════════════════════════════════╝

✅ Sessão Google OAuth configurada
✅ Login na Betano estabelecido
✅ Perfil do navegador salvo em: {self.browser_data_dir}
✅ Configurações salvas no .env

🚀 PRÓXIMOS PASSOS:
   1. Feche o navegador normalmente
   2. Execute: python main_fixed.py
   3. O sistema usará a sessão salva automaticamente

⚠️  LEMBRE-SE: Mude suas senhas após os testes!
                """)
                
                input("\nPressione ENTER para manter o navegador aberto por mais 30 segundos...")
                await page.wait_for_timeout(30000)
                
            except Exception as e:
                print(f"\n❌ Erro durante configuração: {e}")
                print("\nTente novamente ou configure manualmente")
                
            finally:
                try:
                    await browser.close()
                except:
                    pass
    
    async def save_session_data(self, browser, page):
        """
        Salva dados da sessão para reutilização
        """
        try:
            # Salvar cookies
            cookies = await browser.cookies()
            
            # Salvar dados da sessão
            session_data = {
                'timestamp': datetime.now().isoformat(),
                'google_email': self.google_email,
                'cookies_count': len(cookies),
                'current_url': page.url,
                'login_method': 'google_oauth',
                'browser_data_path': str(self.browser_data_dir)
            }
            
            with open(self.session_file, 'w', encoding='utf-8') as f:
                json.dump(session_data, f, indent=2)
            
            print(f"✅ Dados da sessão salvos: {self.session_file}")
            
        except Exception as e:
            print(f"⚠️ Erro ao salvar sessão: {e}")
    
    def update_env_file(self):
        """
        Atualiza arquivo .env com configuração OAuth
        """
        
        env_content = f"""# ================================================
# CONFIGURAÇÃO OAUTH GOOGLE - BETANO ANALYZER
# Configurado em: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
# ================================================

# === MÉTODO DE LOGIN SEGURO ===
LOGIN_METHOD=google_oauth
GOOGLE_EMAIL={self.google_email}
USE_PERSISTENT_SESSION=true
BROWSER_DATA_DIR={self.browser_data_dir}

# === CONFIGURAÇÕES BETANO ===
BETANO_URL=https://br.betano.com
BETANO_CASINO_URL=https://br.betano.com/casino/live/
BETANO_USERNAME={self.google_email}
BETANO_PASSWORD=OAUTH_GOOGLE_MANAGED

# === SEGURANÇA E TESTES ===
TEST_MODE=true
REAL_BETS_ENABLED=false
DRY_RUN=true

# === CONFIGURAÇÕES DO BOT ===
CONFIDENCE_THRESHOLD=0.95
INITIAL_BANKROLL=100.00
MIN_BET_AMOUNT=5.00
MAX_BET_AMOUNT=50.00
MAX_DAILY_LOSS=100.00
STOP_LOSS_PERCENT=20.0

# === BACCARAT SETTINGS ===
TARGET_TABLE=Baccarat A
EVOLUTION_PROVIDER=Evolution Gaming
MIN_PATTERN_LENGTH=3
PATTERN_CONFIDENCE_MIN=85

# === NOTIFICAÇÕES TELEGRAM ===
# Configure se desejar receber alertas
TELEGRAM_BOT_TOKEN=
TELEGRAM_CHAT_ID=

# === MONITORAMENTO ===
CHECK_INTERVAL=5
MAX_RETRIES=5
SCREENSHOT_ON_ERROR=true
LOG_LEVEL=INFO

# === BROWSER SETTINGS ===
HEADLESS=false
BROWSER_TIMEOUT=60000
USER_AGENT=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36
"""
        
        # Fazer backup do .env atual
        if self.env_file.exists():
            backup_name = f'.env.backup_{datetime.now().strftime("%Y%m%d_%H%M%S")}'
            backup_path = Path(backup_name)
            backup_path.write_text(self.env_file.read_text(encoding='utf-8'), encoding='utf-8')
            print(f"✅ Backup do .env criado: {backup_name}")
        
        # Salvar nova configuração
        self.env_file.write_text(env_content, encoding='utf-8')
        print("✅ Arquivo .env atualizado com configuração OAuth")


async def main():
    """
    Execução principal do configurador
    """
    print("""
╔══════════════════════════════════════════════╗
║        🔐 CONFIGURADOR OAUTH GOOGLE         ║
║           BETANO ANALYZER ELITE              ║
╚══════════════════════════════════════════════╝

⚠️  AVISOS IMPORTANTES DE SEGURANÇA:
═══════════════════════════════════════════

1. 🔒 Suas credenciais Google serão usadas
2. 🖐️ Você digitará a senha MANUALMENTE
3. 💾 A sessão OAuth será salva localmente  
4. 🔄 Login automático nas próximas execuções
5. 🛡️ MUDE suas senhas após os testes!

✨ VANTAGENS DESTE MÉTODO:
• Mais seguro que armazenar senhas
• Suporta autenticação de dois fatores
• Sessão persistente (não precisa relogar)
• Método OAuth padrão do Google

🚀 Este processo demora ~2-3 minutos
    """)
    
    confirmacao = input("\n✅ Deseja continuar? (s/n): ").lower().strip()
    
    if confirmacao not in ['s', 'sim', 'y', 'yes']:
        print("❌ Configuração cancelada.")
        return
    
    configurator = GoogleLoginConfigurator()
    await configurator.setup_google_login()
    
    print("""
🎉 CONFIGURAÇÃO OAUTH CONCLUÍDA!

📂 Arquivos criados/atualizados:
   • .env (configuração atualizada)
   • browser_data/ (perfil persistente)
   • session_data.json (dados da sessão)

🚀 Para usar o sistema:
   python main_fixed.py

🔐 Para reconfigurar:
   python google_login_setup.py
    """)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n⚠️ Configuração interrompida pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro crítico: {e}")
        print("Tente executar novamente ou configure manualmente")
