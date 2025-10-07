"""
Sistema Principal ATUALIZADO com suporte OAuth Google
Versão segura sem armazenamento de senhas
"""

import asyncio
import logging
from datetime import datetime
from pathlib import Path
import sys
import json
from dotenv import load_dotenv
import os

# Carregar configurações do .env
load_dotenv()

# Adicionar diretório ao path
sys.path.insert(0, str(Path(__file__).parent))

from core.scraper import BetanoScraper
from core.analyzer import PatternAnalyzer, GameResult
from core.telegram_bot import TelegramSignaler
from config.settings import *

# Configurar logging compatível com Windows
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE, encoding='utf-8'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


class BetanoAnalyzerOAuth:
    """
    Sistema Principal com suporte OAuth Google
    Versão segura e robusta
    """

    def __init__(self):
        self.scraper = None
        self.analyzer = PatternAnalyzer(history_size=50)
        self.signaler = None
        self.is_running = False
        self.last_round_number = 0
        self.session_data = self.load_session_data()
        
    def load_session_data(self):
        """Carrega dados da sessão OAuth se existir"""
        session_file = Path("session_data.json")
        if session_file.exists():
            try:
                with open(session_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                logger.info("Dados da sessao OAuth carregados")
                return data
            except Exception as e:
                logger.warning(f"Erro ao carregar sessao: {e}")
        return None

    def check_oauth_setup(self):
        """Verifica se OAuth está configurado"""
        login_method = os.getenv('LOGIN_METHOD', '')
        browser_data_dir = Path(os.getenv('BROWSER_DATA_DIR', 'browser_data'))
        
        if login_method == 'google_oauth' and browser_data_dir.exists():
            logger.info("Configuracao OAuth Google detectada")
            return True
        else:
            logger.warning("OAuth nao configurado")
            return False

    async def initialize(self):
        """Inicializa sistema com verificação OAuth"""

        logger.info("=" * 60)
        logger.info("BETANO ANALYZER - VERSAO OAUTH SEGURA")
        logger.info("=" * 60)

        # Verificar configuração OAuth
        if not self.check_oauth_setup():
            logger.error("OAuth Google nao configurado!")
            logger.info("Execute primeiro: python google_login_setup.py")
            return False

        # Configurar Telegram (opcional)
        telegram_token = os.getenv('TELEGRAM_BOT_TOKEN', '')
        if telegram_token and not telegram_token.startswith('123456'):
            try:
                chat_id = os.getenv('TELEGRAM_CHAT_ID', '')
                self.signaler = TelegramSignaler(telegram_token, chat_id)
                logger.info("Bot Telegram configurado")
            except Exception as e:
                logger.warning(f"Erro Telegram: {e}")
                self.signaler = None
        else:
            logger.info("Telegram nao configurado - apenas logs")
            self.signaler = None

        # Inicializar scraper com OAuth
        logger.info("Inicializando scraper com sessao OAuth...")
        try:
            # Usar URL e configuração OAuth
            betano_url = os.getenv('BETANO_URL', 'https://br.betano.com')
            self.scraper = BetanoScraperOAuth(betano_url)
            
            success = await self.scraper.start_with_oauth()
            if success:
                logger.info("Scraper OAuth inicializado com sucesso")
                return True
            else:
                logger.error("Falha na inicializacao OAuth")
                return False
                
        except Exception as e:
            logger.error(f"Erro ao inicializar: {e}")
            return False

    async def analyze_data(self):
        """Análise de padrões com dados OAuth"""
        try:
            if not self.scraper:
                return

            # Coletar dados usando sessão OAuth
            data = await self.scraper.collect_game_data()
            
            if not data:
                logger.debug("Nenhum dado coletado nesta iteracao")
                return

            # Verificar novos resultados
            current_round = data.get('round_number', 0)
            if current_round <= self.last_round_number:
                return

            # Processar resultado
            result = data.get('last_result', '')
            if result in ['P', 'B']:  # Player ou Banker
                game_result = GameResult(
                    round_number=current_round,
                    result=result,
                    timestamp=datetime.now()
                )

                logger.info(f"Novo resultado: Round {current_round} -> {result}")

                # Análise de padrões
                patterns = self.analyzer.analyze_patterns(game_result)
                
                if patterns:
                    logger.info(f"Padroes detectados: {len(patterns)}")
                    
                    for pattern in patterns:
                        confidence = getattr(pattern, 'confidence', 0)
                        pattern_type = getattr(pattern, 'type', 'unknown')
                        
                        logger.info(f"Padrao: {pattern_type} (confianca: {confidence}%)")
                        
                        # Enviar alertas se configurado e confiança alta
                        min_confidence = int(os.getenv('CONFIDENCE_THRESHOLD', 95))
                        if self.signaler and confidence >= min_confidence:
                            try:
                                await self.signaler.send_signal(pattern)
                                logger.info("Alerta Telegram enviado")
                            except Exception as e:
                                logger.error(f"Erro ao enviar alerta: {e}")

                self.last_round_number = current_round

        except Exception as e:
            logger.error(f"Erro na analise: {e}")

    async def run(self):
        """Loop principal do sistema OAuth"""
        try:
            # Inicialização
            if not await self.initialize():
                logger.error("Falha na inicializacao - abortando")
                return
            
            self.is_running = True
            logger.info("Iniciando monitoramento em tempo real...")
            
            check_interval = int(os.getenv('CHECK_INTERVAL', 5))
            error_count = 0
            max_errors = 10
            
            while self.is_running:
                try:
                    await self.analyze_data()
                    error_count = 0  # Reset contador de erros
                    await asyncio.sleep(check_interval)
                    
                except KeyboardInterrupt:
                    logger.info("Interrupcao pelo usuario (Ctrl+C)")
                    break
                    
                except Exception as e:
                    error_count += 1
                    logger.error(f"Erro no loop principal ({error_count}/{max_errors}): {e}")
                    
                    if error_count >= max_errors:
                        logger.error("Muitos erros consecutivos - parando sistema")
                        break
                        
                    await asyncio.sleep(10)  # Aguardar mais tempo em caso de erro
                    
        except Exception as e:
            logger.error(f"Erro fatal do sistema: {e}")
        finally:
            await self.shutdown()

    async def shutdown(self):
        """Encerramento limpo do sistema"""
        logger.info("Encerrando sistema...")
        self.is_running = False
        
        if self.scraper:
            try:
                await self.scraper.stop()
                logger.info("Scraper finalizado")
            except Exception as e:
                logger.error(f"Erro ao fechar scraper: {e}")
        
        logger.info("Sistema encerrado com sucesso")


class BetanoScraperOAuth:
    """
    Scraper que usa sessão OAuth persistente
    """
    
    def __init__(self, url):
        self.url = url
        self.browser = None
        self.page = None
        self.playwright = None
        self.browser_data_dir = Path(os.getenv('BROWSER_DATA_DIR', 'browser_data'))
        
    async def start_with_oauth(self):
        """Inicia navegador usando sessão OAuth salva"""
        try:
            from playwright.async_api import async_playwright
            
            self.playwright = await async_playwright().__aenter__()
            
            logger.info("Iniciando navegador com sessao OAuth...")
            
            # Usar contexto persistente com dados salvos
            self.browser = await self.playwright.chromium.launch_persistent_context(
                user_data_dir=str(self.browser_data_dir),
                headless=os.getenv('HEADLESS', 'false').lower() == 'true',
                args=[
                    '--disable-blink-features=AutomationControlled',
                    '--disable-web-security',
                    '--no-first-run',
                ],
                viewport={'width': 1920, 'height': 1080},
                locale='pt-BR',
                timezone_id='America/Sao_Paulo'
            )
            
            # Usar página existente ou criar nova
            if self.browser.pages:
                self.page = self.browser.pages[0]
            else:
                self.page = await self.browser.new_page()
            
            # Testar acesso à Betano
            logger.info("Testando acesso com sessao salva...")
            await self.page.goto(self.url, timeout=30000)
            await self.page.wait_for_load_state('networkidle')
            
            # Verificar se ainda está logado
            logged_in = await self.check_login_status()
            
            if logged_in:
                logger.info("Sessao OAuth valida - login automatico bem-sucedido")
                return True
            else:
                logger.warning("Sessao OAuth expirada - execute google_login_setup.py novamente")
                return False
                
        except Exception as e:
            logger.error(f"Erro ao iniciar com OAuth: {e}")
            return False
    
    async def check_login_status(self):
        """Verifica se ainda está logado na Betano"""
        try:
            # Indicadores de login
            login_indicators = [
                '.balance', '.user-balance', '.wallet',
                '[class*="logged"]', '[class*="user"]',
                'button:has-text("Sair")', 'a:has-text("Sair")'
            ]
            
            for indicator in login_indicators:
                try:
                    element = await self.page.wait_for_selector(indicator, timeout=3000)
                    if element:
                        return True
                except:
                    continue
                    
            return False
            
        except Exception as e:
            logger.error(f"Erro ao verificar login: {e}")
            return False
    
    async def collect_game_data(self):
        """Coleta dados do jogo usando sessão OAuth"""
        try:
            if not self.page:
                return None
            
            # Navegar para área de casino se necessário
            casino_url = os.getenv('BETANO_CASINO_URL', 'https://br.betano.com/casino/live/')
            current_url = self.page.url
            
            if 'casino' not in current_url.lower():
                await self.page.goto(casino_url, timeout=20000)
                await self.page.wait_for_load_state('networkidle')
            
            # Implementar coleta de dados do Baccarat
            # Esta é uma implementação base - deve ser expandida
            data = {
                'timestamp': datetime.now().isoformat(),
                'round_number': 1,  # Implementar detecção real
                'last_result': 'P',  # Implementar detecção real
                'url': self.page.url
            }
            
            return data
            
        except Exception as e:
            logger.error(f"Erro ao coletar dados: {e}")
            return None
    
    async def stop(self):
        """Para o scraper mantendo sessão"""
        try:
            if self.browser:
                await self.browser.close()
            if self.playwright:
                await self.playwright.__aexit__(None, None, None)
        except Exception as e:
            logger.error(f"Erro ao parar scraper: {e}")


async def main():
    """Função principal"""
    system = BetanoAnalyzerOAuth()
    
    try:
        await system.run()
    except KeyboardInterrupt:
        logger.info("Sistema interrompido pelo usuario")
    except Exception as e:
        logger.error(f"Erro critico: {e}")


if __name__ == "__main__":
    print("""
╔══════════════════════════════════════════════╗
║       BETANO ANALYZER - VERSÃO OAUTH        ║
║              SISTEMA SEGURO                  ║
╚══════════════════════════════════════════════╝

🔐 Este sistema usa login OAuth Google (mais seguro)
📱 Configure Telegram no .env para receber alertas
🎰 Monitora Baccarat em tempo real

⚠️  Para configurar OAuth pela primeira vez:
   python google_login_setup.py

🚀 Para executar o sistema:
   python main_oauth.py
    """)
    
    asyncio.run(main())
