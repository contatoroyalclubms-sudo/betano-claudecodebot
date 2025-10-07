"""
Script corrigido para resolver problemas de encoding e timeout
"""

import asyncio
import logging
from datetime import datetime
from pathlib import Path
import sys

# Adicionar diretório ao path
sys.path.insert(0, str(Path(__file__).parent))

from core.scraper import BetanoScraper
from core.analyzer import PatternAnalyzer, GameResult
from core.telegram_bot import TelegramSignaler
from config.settings import *

# Configurar logging sem emojis
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE, encoding='utf-8'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


class BetanoAnalyzerSystem:
    """
    Sistema Principal - Orquestrador Corrigido
    """

    def __init__(self):
        self.scraper = None
        self.analyzer = PatternAnalyzer(history_size=50)
        self.signaler = None
        self.is_running = False
        self.last_round_number = 0

    async def initialize(self):
        """Inicializa todos os componentes"""

        logger.info("=" * 60)
        logger.info("BETANO BACARAT ANALYZER - INICIANDO")
        logger.info("=" * 60)

        # 1. Verificar configurações do Telegram
        if not TELEGRAM_BOT_TOKEN or TELEGRAM_BOT_TOKEN.startswith("123456"):
            logger.warning("Bot Telegram não configurado - rodando sem notificações")
            logger.info("Configure TELEGRAM_BOT_TOKEN e TELEGRAM_CHAT_ID no arquivo .env")
            self.signaler = None
        else:
            try:
                self.signaler = TelegramSignaler(TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID)
                logger.info("Bot Telegram inicializado com sucesso")
            except Exception as e:
                logger.error(f"Erro ao inicializar Telegram: {e}")
                self.signaler = None

        # 2. Inicializar scraper
        logger.info("Inicializando scraper...")
        try:
            self.scraper = BetanoScraper(BETANO_URL)
            await self.scraper.start()
            logger.info("Scraper inicializado com sucesso")
        except Exception as e:
            logger.error(f"Erro ao inicializar scraper: {e}")
            # Tentar uma URL alternativa ou configuração mais tolerante
            logger.info("Tentando configuração alternativa...")
            try:
                # URL mais simples para testes
                test_url = "https://www.betano.bet.br/"
                self.scraper = BetanoScraper(test_url)
                await self.scraper.start()
                logger.info("Scraper inicializado com URL alternativa")
            except Exception as e2:
                logger.error(f"Falha total na inicialização: {e2}")
                raise

        logger.info("Sistema inicializado com sucesso!")

    async def analyze_data(self):
        """Coleta dados e analisa padrões"""
        try:
            if not self.scraper:
                return

            # Coletar dados da página
            data = await self.scraper.collect_game_data()
            
            if not data:
                logger.debug("Nenhum dado coletado")
                return

            # Verificar se há novos resultados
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

                # Analisar padrões
                patterns = self.analyzer.analyze_patterns(game_result)
                
                if patterns:
                    logger.info(f"Padrões detectados: {patterns}")
                    
                    # Enviar sinais se configurado
                    if self.signaler:
                        for pattern in patterns:
                            if pattern.confidence >= PATTERNS['CONFIDENCE_THRESHOLD']:
                                await self.signaler.send_signal(pattern)

                self.last_round_number = current_round

        except Exception as e:
            logger.error(f"Erro na análise: {e}")

    async def run(self):
        """Loop principal do sistema"""
        try:
            await self.initialize()
            
            self.is_running = True
            logger.info("Iniciando monitoramento...")
            
            while self.is_running:
                try:
                    await self.analyze_data()
                    await asyncio.sleep(SCRAPE_INTERVAL)
                    
                except KeyboardInterrupt:
                    logger.info("Interrupção pelo usuário")
                    break
                except Exception as e:
                    logger.error(f"Erro no loop principal: {e}")
                    await asyncio.sleep(5)  # Aguardar antes de tentar novamente
                    
        except Exception as e:
            logger.error(f"Erro fatal: {e}")
        finally:
            await self.shutdown()

    async def shutdown(self):
        """Encerra o sistema"""
        logger.info("Encerrando sistema...")
        self.is_running = False
        
        if self.scraper:
            try:
                await self.scraper.stop()
            except:
                pass
        
        logger.info("Sistema encerrado com sucesso")


async def main():
    """Função principal"""
    system = BetanoAnalyzerSystem()
    
    try:
        await system.run()
    except KeyboardInterrupt:
        logger.info("Sistema interrompido pelo usuário")
    except Exception as e:
        logger.error(f"Erro crítico: {e}")


if __name__ == "__main__":
    asyncio.run(main())
