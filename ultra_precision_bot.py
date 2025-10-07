"""
🎯 BOT DE PRECISÃO MÁXIMA - BACCARAT A EVOLUTION
Só opera com 100% de confluência entre os 5 gráficos
SEM Martingale | SEM gestão automática | APENAS sinais perfeitos
"""

import asyncio
import logging
import os
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
import json

from evolution_baccarat_analyzer import EvolutionBaccaratAnalyzer
from confluence_system import ConfluenceAnalyzer, ConfluenceTracker
from evolution_patterns import EvolutionPatternDetector
from core.telegram_bot import TelegramNotifier

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/ultra_precision_bot.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class UltraPrecisionBot:
    """
    BOT DE PRECISÃO MÁXIMA
    - Analisa os 5 gráficos Evolution
    - Só sinaliza com 100% de confluência
    - Apostas fixas (sem Martingale)
    - Controle total do usuário
    """

    def __init__(self):
        # Componentes principais
        self.evolution_analyzer = EvolutionBaccaratAnalyzer()
        self.confluence_analyzer = ConfluenceAnalyzer()
        self.pattern_detector = EvolutionPatternDetector()
        self.confluence_tracker = ConfluenceTracker()

        # Telegram
        telegram_token = os.getenv("TELEGRAM_BOT_TOKEN")
        telegram_chat = os.getenv("TELEGRAM_CHAT_ID")
        self.telegram = TelegramNotifier(telegram_token, telegram_chat) if telegram_token else None

        # Configurações de precisão máxima
        self.config = {
            'mode': 'ULTRA_PRECISION',
            'min_confluence': 1.0,  # 100% confluência
            'min_pattern_strength': 0.65,
            'betting_strategy': 'FLAT',  # Aposta fixa
            'bet_amount': 25.00,  # Valor fixo - ALTERADO PARA R$ 25,00
            'require_all_5_roads': True,
            'wait_for_perfect_signal': True,
            'max_signals_per_session': 10,
            'min_data_points': 15
        }

        # Estado
        self.session_data = {
            'start_time': datetime.now(),
            'signals_sent': 0,
            'signals_correct': 0,
            'current_bankroll': 1000.0,
            'initial_bankroll': 1000.0,
            'total_profit': 0.0
        }

        # Diretórios
        self.data_dir = Path("data/ultra_precision")
        self.data_dir.mkdir(parents=True, exist_ok=True)

    async def initialize(self):
        """Inicializa todos os componentes"""

        print("""
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║     🎯 BACCARAT A EVOLUTION - PRECISÃO MÁXIMA 🎯          ║
║                                                            ║
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║  MODO: 100% CONFLUÊNCIA ENTRE OS 5 GRÁFICOS               ║
║  ESTRATÉGIA: Apostas Fixas (SEM Martingale)               ║
║  CONTROLE: Manual (você decide quando apostar)            ║
║                                                            ║
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║  📊 Análise dos 5 Gráficos Evolution:                      ║
║     1. Main Road (Estrada Principal)                      ║
║     2. Bead Plate (Prato de Contas)                       ║
║     3. Big Eye Road                                       ║
║     4. Small Road                                         ║
║     5. Cockroach Road                                     ║
║                                                            ║
║  🎯 SINAL ENVIADO APENAS SE TODOS CONCORDAREM!            ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
        """)

        logger.info("🚀 Inicializando Bot de Precisão Máxima...")

        # Inicializar Evolution analyzer
        await self.evolution_analyzer.initialize(headless=False)

        # Login
        email = os.getenv("BETANO_EMAIL")
        password = os.getenv("BETANO_PASSWORD")

        if email and password:
            logger.info("🔐 Fazendo login na Betano...")
            await self.evolution_analyzer.navigate_to_baccarat_a(email, password)
        else:
            logger.warning("⚠️ Credenciais não configuradas. Configure .env")
            logger.info("ℹ️ Navegue manualmente para Baccarat A")
            input("Pressione ENTER quando estiver no jogo...")

        logger.info("✅ Bot inicializado e pronto!")

    async def run(self):
        """Loop principal do bot"""

        await self.initialize()

        logger.info("\n🎮 Iniciando análise contínua...\n")

        rounds_analyzed = 0

        while True:
            try:
                logger.info(f"\n{'='*60}")
                logger.info(f"🔄 Rodada {rounds_analyzed + 1} - Analisando...")
                logger.info(f"{'='*60}\n")

                # 1. Capturar e analisar TODOS os 5 gráficos
                logger.info("📸 Capturando os 5 gráficos Evolution...")
                roads_analysis = await self.evolution_analyzer.capture_and_analyze_all_roads()

                # 2. Detectar padrões Evolution específicos
                main_sequence = roads_analysis.get('main_road', {}).get('sequence', [])

                if len(main_sequence) >= self.config['min_data_points']:
                    logger.info("🔍 Detectando padrões Evolution...")
                    evolution_patterns = self.pattern_detector.detect_all_patterns(main_sequence)

                    if evolution_patterns:
                        logger.info(f"🎯 {len(evolution_patterns)} padrão(ões) Evolution detectado(s)!")
                        for pattern in evolution_patterns.values():
                            logger.info(f"   ✓ {pattern.name}: {pattern.description}")

                    # Adicionar ao roads_analysis
                    roads_analysis['evolution_patterns'] = evolution_patterns
                else:
                    logger.info(f"⏳ Aguardando mais dados ({len(main_sequence)}/{self.config['min_data_points']})...")
                    evolution_patterns = {}

                # 3. Analisar confluência TOTAL
                logger.info("\n🎯 Verificando confluência entre os 5 gráficos...")
                confluence_signal = self.confluence_analyzer.analyze_confluence(roads_analysis)

                # Registrar verificação
                self.confluence_tracker.add_confluence_check(confluence_signal)

                # 4. Mostrar resultado
                report = self.confluence_analyzer.format_confluence_report(confluence_signal)
                print(report)

                # 5. Se há confluência PERFEITA, enviar sinal
                if confluence_signal.has_confluence:
                    await self.handle_perfect_signal(confluence_signal, evolution_patterns)

                # 6. Estatísticas da sessão
                self.print_session_stats()

                # 7. Aguardar próxima rodada
                logger.info("\n⏰ Aguardando próxima rodada...")
                await self.wait_for_next_round()

                rounds_analyzed += 1

                # Verificar limites
                if self.session_data['signals_sent'] >= self.config['max_signals_per_session']:
                    logger.info(f"\n✅ Limite de {self.config['max_signals_per_session']} sinais atingido!")
                    logger.info("Encerrando sessão...")
                    break

            except KeyboardInterrupt:
                logger.info("\n\n⏹️ Encerrando por solicitação do usuário...")
                break

            except Exception as e:
                logger.error(f"❌ Erro: {e}", exc_info=True)
                await asyncio.sleep(10)

        # Finalizar
        await self.finalize_session()

    async def handle_perfect_signal(self, signal, evolution_patterns):
        """Trata sinal com confluência perfeita"""

        self.session_data['signals_sent'] += 1

        logger.info("\n" + "🎉" * 30)
        logger.info("🎯 SINAL PERFEITO DETECTADO! TODOS OS 5 GRÁFICOS CONCORDAM!")
        logger.info("🎉" * 30 + "\n")

        # Formatar mensagem Telegram
        telegram_message = f"""
🎯🔥 **SINAL DE PRECISÃO MÁXIMA** 🔥🎯

**ENTRADA: {signal.signal}**

**Confiança:** {signal.confidence*100:.1f}%
**Força:** {signal.strength}

**📊 CONFLUÊNCIA DOS 5 GRÁFICOS:**
"""

        for road, data in signal.details.items():
            status = "✅" if data['prediction'] == signal.signal else "⚠️"
            telegram_message += f"\n{status} **{road.upper()}:** {data['prediction']} ({data['confidence']*100:.0f}%)"

        if evolution_patterns:
            telegram_message += f"\n\n**🎯 PADRÕES EVOLUTION DETECTADOS:**"
            for pattern in evolution_patterns.values():
                if pattern.prediction == signal.signal:
                    telegram_message += f"\n✅ {pattern.name} ({pattern.confidence*100:.0f}%)"

        telegram_message += f"""

**💰 RECOMENDAÇÃO:**
Apostar **R$ {self.config['bet_amount']:.2f}** em **{signal.signal}**

**📈 SESSÃO:**
Sinais enviados: {self.session_data['signals_sent']}
Taxa de acerto: {self.confluence_tracker.get_accuracy()*100:.1f}%

⏰ {datetime.now().strftime('%H:%M:%S')}

**⚠️ VOCÊ DECIDE SE APOSTA!**
"""

        # Enviar Telegram
        if self.telegram:
            await self.telegram.send_message(telegram_message)
            logger.info("📱 Sinal enviado via Telegram!")

        # Salvar sinal
        self.save_signal({
            'timestamp': signal.timestamp.isoformat(),
            'signal': signal.signal,
            'confidence': signal.confidence,
            'details': signal.details,
            'evolution_patterns': [p.name for p in evolution_patterns.values()] if evolution_patterns else []
        })

        # Aguardar usuário informar resultado
        logger.info("\n📝 Após apostar, informe o resultado:")
        logger.info("   Digite 'B' se saiu BANKER")
        logger.info("   Digite 'P' se saiu PLAYER")
        logger.info("   Digite 'S' se pulou o sinal\n")

    async def wait_for_next_round(self):
        """Aguarda próxima rodada do Evolution"""

        # Evolution Baccarat típico: 30-50 segundos por rodada
        wait_time = 40

        logger.info(f"⏳ Aguardando {wait_time}s para próxima análise...")
        await asyncio.sleep(wait_time)

    def print_session_stats(self):
        """Imprime estatísticas da sessão"""

        stats = self.confluence_tracker.get_statistics()

        print(f"""
╔════════════════════════════════════════╗
║  📊 ESTATÍSTICAS DA SESSÃO             ║
╠════════════════════════════════════════╣
║  Análises: {stats['total_checks']:>28} ║
║  Sinais com confluência: {stats['signals_with_confluence']:>14} ║
║  Taxa confluência: {stats['confluence_rate']*100:>18.1f}% ║
║  Sinais corretos: {stats['signals_correct']:>19} ║
║  Taxa de acerto: {stats['accuracy']*100:>20.1f}% ║
╠════════════════════════════════════════╣
║  💰 Banca: R$ {self.session_data['current_bankroll']:>22.2f} ║
║  Lucro: R$ {self.session_data['total_profit']:>25.2f} ║
╚════════════════════════════════════════╝
        """)

    def save_signal(self, signal_data):
        """Salva sinal em arquivo"""

        signals_file = self.data_dir / "perfect_signals.json"

        signals = []
        if signals_file.exists():
            with open(signals_file, 'r') as f:
                signals = json.load(f)

        signals.append(signal_data)

        with open(signals_file, 'w') as f:
            json.dump(signals, f, indent=2)

        logger.info(f"💾 Sinal salvo: {signals_file}")

    async def finalize_session(self):
        """Finaliza sessão"""

        logger.info("\n📊 Gerando relatório final...")

        # Relatório
        stats = self.confluence_tracker.get_statistics()

        final_report = f"""
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║           📊 RELATÓRIO FINAL DA SESSÃO 📊                  ║
║                                                            ║
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║  Início: {self.session_data['start_time'].strftime('%d/%m/%Y %H:%M:%S'):^47} ║
║  Fim: {datetime.now().strftime('%d/%m/%Y %H:%M:%S'):^50} ║
║                                                            ║
╠════════════════════════════════════════════════════════════╣
║  ANÁLISES                                                  ║
╠════════════════════════════════════════════════════════════╣
║  Total de análises: {stats['total_checks']:>38} ║
║  Sinais com confluência: {stats['signals_with_confluence']:>33} ║
║  Taxa de confluência: {stats['confluence_rate']*100:>36.1f}% ║
║                                                            ║
╠════════════════════════════════════════════════════════════╣
║  PERFORMANCE                                               ║
╠════════════════════════════════════════════════════════════╣
║  Sinais enviados: {self.session_data['signals_sent']:>42} ║
║  Sinais corretos: {stats['signals_correct']:>42} ║
║  Taxa de acerto: {stats['accuracy']*100:>43.1f}% ║
║                                                            ║
╠════════════════════════════════════════════════════════════╣
║  FINANCEIRO                                                ║
╠════════════════════════════════════════════════════════════╣
║  Banca inicial: R$ {self.session_data['initial_bankroll']:>38.2f} ║
║  Banca final: R$ {self.session_data['current_bankroll']:>40.2f} ║
║  Lucro/Prejuízo: R$ {self.session_data['total_profit']:>37.2f} ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
"""

        print(final_report)

        # Salvar relatório
        report_file = self.data_dir / f"relatorio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(final_report)

        logger.info(f"💾 Relatório salvo: {report_file}")

        # Fechar navegador
        await self.evolution_analyzer.close()

        logger.info("\n✅ Sessão encerrada com sucesso!")


async def main():
    """Função principal"""

    bot = UltraPrecisionBot()

    try:
        await bot.run()
    except KeyboardInterrupt:
        logger.info("\n⏹️ Encerrando...")
    except Exception as e:
        logger.error(f"❌ Erro fatal: {e}", exc_info=True)
    finally:
        if bot.evolution_analyzer.browser:
            await bot.evolution_analyzer.close()


if __name__ == "__main__":
    asyncio.run(main())
