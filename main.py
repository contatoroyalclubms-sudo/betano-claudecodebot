"""
BETANO BACARAT ANALYZER - Sistema Principal
Versão Funcional e Otimizada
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

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


class BetanoAnalyzerSystem:
    """
    Sistema Principal - Orquestrador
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
        logger.info("🚀 BETANO BACARAT ANALYZER - INICIANDO")
        logger.info("=" * 60)

        # 1. Verificar configurações
        if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
            logger.warning("⚠️ Bot Telegram não configurado - rodando sem notificações")
            logger.info("📝 Configure TELEGRAM_BOT_TOKEN e TELEGRAM_CHAT_ID no .env")
        else:
            self.signaler = TelegramSignaler(TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID)
            await self.signaler.send_startup_message()

        # 2. Inicializar scraper
        logger.info("🌐 Inicializando scraper...")
        self.scraper = BetanoScraper(BETANO_URL)

        try:
            await self.scraper.start()

            # Capturar screenshot inicial
            await self.scraper.capture_screenshot("system_start")

            # Analisar estrutura da página
            structure = await self.scraper.get_page_structure()

            # Verificar iframe
            has_iframe = await self.scraper.check_for_iframe()

            # Ativar listener de rede
            await self.scraper.listen_to_network()

            logger.info("✅ Scraper inicializado com sucesso")

        except Exception as e:
            logger.error(f"❌ Erro ao inicializar scraper: {e}")
            raise

        # 3. Sistema pronto
        self.is_running = True
        logger.info("✅ SISTEMA PRONTO!")
        logger.info("👀 Monitorando padrões...")

    async def monitor_loop(self):
        """
        Loop principal de monitoramento
        FASE 1: Coletar dados manualmente e testar análise
        """

        logger.info("\n" + "=" * 60)
        logger.info("📊 MODO DE COLETA MANUAL ATIVO")
        logger.info("=" * 60)
        logger.info("\n📝 INSTRUÇÕES:")
        logger.info("   1. Observe os resultados no site da Betano")
        logger.info("   2. Digite os resultados aqui no formato:")
        logger.info("      P (Player), B (Banker), T (Tie)")
        logger.info("   3. O sistema analisará e enviará sinais")
        logger.info("   4. Digite 'quit' para sair\n")

        round_number = 1

        while self.is_running:
            try:
                # Input manual do usuário
                result_input = input(f"Rodada {round_number} - Resultado (P/B/T): ").strip().upper()

                if result_input == 'QUIT':
                    logger.info("🛑 Encerrando sistema...")
                    break

                if result_input not in ['P', 'B', 'T']:
                    logger.warning("⚠️ Entrada inválida. Use P, B ou T")
                    continue

                # Converter para formato completo
                outcome_map = {
                    'P': 'PLAYER',
                    'B': 'BANKER',
                    'T': 'TIE'
                }

                outcome = outcome_map[result_input]

                # Criar resultado
                game_result = GameResult(
                    outcome=outcome,
                    timestamp=datetime.now(),
                    table_id='MANUAL_INPUT',
                    round_number=round_number
                )

                # Adicionar ao analisador
                self.analyzer.add_result(game_result)

                logger.info(f"✅ Resultado registrado: {outcome}")

                # Mostrar estatísticas
                stats = self.analyzer.get_stats_summary()
                logger.info(f"📊 Stats: P={stats['player_wins']} B={stats['banker_wins']} T={stats['ties']}")
                logger.info(f"📈 Últimos 10: {stats['last_10']}")

                # Analisar padrões
                await self.analyze_and_signal()

                round_number += 1

                print()  # Linha em branco

            except KeyboardInterrupt:
                logger.info("\n⚠️ Interrompido pelo usuário")
                break

            except Exception as e:
                logger.error(f"❌ Erro no loop: {e}")

    async def analyze_and_signal(self):
        """Analisa padrões e envia sinais"""

        # Buscar melhor sinal
        best_pattern = self.analyzer.get_best_signal(
            min_confidence=PATTERNS['CONFIDENCE_THRESHOLD']
        )

        if best_pattern:

            logger.info("=" * 60)
            logger.info(f"🎯 SINAL DETECTADO!")
            logger.info(f"   Tipo: {best_pattern.type}")
            logger.info(f"   Predição: {best_pattern.prediction}")
            logger.info(f"   Confiança: {best_pattern.confidence:.1f}%")
            logger.info(f"   Detalhes: {best_pattern.details}")
            logger.info("=" * 60)

            # Enviar para Telegram se configurado
            if self.signaler:
                await self.signaler.send_signal(best_pattern)

        else:
            logger.info("⏳ Aguardando padrões mais fortes...")

    async def automated_monitor_loop(self):
        """
        Loop automático (para quando conseguir extrair dados do site)
        """

        logger.info("🤖 Modo automático - Monitorando site...")

        while self.is_running:
            try:
                # Aqui você implementará a extração real quando descobrir como
                # Por enquanto, usar modo manual

                results = await self.scraper.extract_game_results()

                if results:
                    for result in results:
                        self.analyzer.add_result(result)

                    await self.analyze_and_signal()

                await asyncio.sleep(SCRAPE_INTERVAL)

            except Exception as e:
                logger.error(f"❌ Erro no monitor automático: {e}")
                await asyncio.sleep(5)

    async def run(self):
        """Executa o sistema"""

        try:
            await self.initialize()

            # Usar modo manual por enquanto
            await self.monitor_loop()

        except KeyboardInterrupt:
            logger.info("\n⚠️ Sistema interrompido")

        except Exception as e:
            logger.error(f"❌ Erro fatal: {e}")
            raise

        finally:
            await self.shutdown()

    async def shutdown(self):
        """Encerra o sistema"""

        logger.info("🛑 Encerrando sistema...")

        self.is_running = False

        if self.scraper:
            await self.scraper.stop()

        # Enviar estatísticas finais
        if self.signaler:
            stats = self.analyzer.get_stats_summary()
            await self.signaler.send_stats(stats)
            await self.signaler.send_alert("Sistema encerrado", "INFO")

        logger.info("✅ Sistema encerrado com sucesso")


async def main():
    """Função principal"""

    system = BetanoAnalyzerSystem()

    try:
        await system.run()

    except Exception as e:
        logger.error(f"❌ Erro crítico: {e}")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
