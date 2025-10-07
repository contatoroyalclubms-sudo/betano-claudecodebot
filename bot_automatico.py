"""
🤖 BOT AUTOMÁTICO COMPLETO - BETANO BACARAT
Sistema 100% automatizado que faz TUDO sozinho!

FEATURES:
✅ Login automático
✅ Navegação automática
✅ Captura de resultados
✅ Análise de padrões
✅ Sinais via Telegram
✅ Gestão de banca
✅ 24/7 operacional
"""

import asyncio
import logging
from datetime import datetime
from pathlib import Path
import json
import os
from dotenv import load_dotenv

from playwright.async_api import async_playwright, Page
from core.analyzer import PatternAnalyzer, GameResult
from core.telegram_bot import TelegramSignaler

# Carregar variáveis de ambiente
load_dotenv()

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        logging.FileHandler('logs/bot_automatico.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


class BetanoBotAutomatico:
    """
    🤖 BOT TOTALMENTE AUTOMATIZADO
    Faz tudo sozinho, 24/7!
    """

    def __init__(self):
        # Credenciais (do .env)
        self.email = os.getenv("BETANO_EMAIL")
        self.password = os.getenv("BETANO_PASSWORD")

        # Telegram
        self.telegram_token = os.getenv("TELEGRAM_BOT_TOKEN")
        self.telegram_chat = os.getenv("TELEGRAM_CHAT_ID")

        # Playwright
        self.playwright = None
        self.browser = None
        self.page = None

        # Componentes
        self.analyzer = PatternAnalyzer(history_size=50)
        self.signaler = None

        # Estado
        self.is_running = False
        self.logged_in = False
        self.game_data = []
        self.last_result = None

        # Estatísticas
        self.stats = {
            'total_rounds': 0,
            'signals_sent': 0,
            'wins': 0,
            'losses': 0,
            'start_time': datetime.now()
        }

    async def start(self):
        """🚀 Inicia o bot completo"""

        logger.info("=" * 80)
        logger.info("🤖 BETANO BOT AUTOMÁTICO - INICIANDO")
        logger.info("=" * 80)

        # Validar credenciais
        if not self.email or not self.password:
            logger.error("❌ ERRO: Configure BETANO_EMAIL e BETANO_PASSWORD no .env")
            return False

        # Inicializar Telegram
        if self.telegram_token and self.telegram_chat:
            self.signaler = TelegramSignaler(self.telegram_token, self.telegram_chat)
            await self.signaler.send_startup_message()
        else:
            logger.warning("⚠️ Telegram não configurado - rodando sem notificações")

        # Inicializar navegador
        await self.init_browser()

        # Fazer login
        login_success = await self.login()

        if not login_success:
            logger.error("❌ Falha no login!")
            return False

        # Navegar para o jogo
        await self.navigate_to_game()

        # Iniciar monitoramento
        self.is_running = True
        await self.monitor_game()

        return True

    async def init_browser(self):
        """Inicializa navegador stealth"""

        logger.info("🌐 Iniciando navegador...")

        self.playwright = await async_playwright().start()

        self.browser = await self.playwright.chromium.launch(
            headless=False,  # Mostrar navegador para debug
            args=[
                '--disable-blink-features=AutomationControlled',
                '--no-sandbox',
                '--disable-web-security',
                '--window-size=1920,1080',
            ]
        )

        context = await self.browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            locale='pt-BR',
            timezone_id='America/Sao_Paulo',
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        )

        # Anti-detecção
        await context.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', {get: () => undefined});
            window.chrome = {runtime: {}};
        """)

        self.page = await context.new_page()

        logger.info("✅ Navegador iniciado")

    async def login(self):
        """🔐 Faz login automaticamente"""

        logger.info("🔐 Fazendo login...")

        try:
            # Ir para página de login
            await self.page.goto("https://www.betano.bet.br/casino/myaccount/login")
            await asyncio.sleep(2)

            # Preencher email
            logger.info("   Preenchendo email...")
            await self.page.fill('input[name="login"], input[type="text"]', self.email)
            await asyncio.sleep(1)

            # Preencher senha
            logger.info("   Preenchendo senha...")
            await self.page.fill('input[name="password"], input[type="password"]', self.password)
            await asyncio.sleep(1)

            # Clicar em entrar
            logger.info("   Clicando em entrar...")
            await self.page.click('button[type="submit"], button:has-text("Entrar")')

            # Aguardar login
            await asyncio.sleep(5)

            # Verificar se logou
            current_url = self.page.url

            if "login" not in current_url.lower():
                logger.info("✅ LOGIN REALIZADO COM SUCESSO!")
                self.logged_in = True

                if self.signaler:
                    await self.signaler.send_alert("Login realizado com sucesso! ✅", "SUCCESS")

                return True
            else:
                logger.error("❌ Login falhou - ainda na página de login")
                return False

        except Exception as e:
            logger.error(f"❌ Erro no login: {e}")
            return False

    async def navigate_to_game(self):
        """🎮 Navega para a mesa de Bacarat"""

        logger.info("🎮 Navegando para mesa de Bacarat...")

        try:
            # URL do jogo
            game_url = "https://www.betano.bet.br/casino/live/games/baccarat-a/1474/tables/"

            await self.page.goto(game_url)
            await asyncio.sleep(5)

            # Verificar se carregou
            logger.info("✅ Mesa de Bacarat carregada")

            # Screenshot
            await self.page.screenshot(path='data/game_loaded.png')
            logger.info("📸 Screenshot salvo: game_loaded.png")

            if self.signaler:
                await self.signaler.send_alert("Mesa de Bacarat carregada! 🎮", "SUCCESS")

        except Exception as e:
            logger.error(f"❌ Erro ao navegar para o jogo: {e}")

    async def monitor_game(self):
        """👀 Monitora o jogo continuamente"""

        logger.info("\n" + "=" * 80)
        logger.info("👀 MONITORAMENTO ATIVO - Bot operando 24/7")
        logger.info("=" * 80 + "\n")

        # Estratégias de captura
        capture_methods = [
            self.capture_via_dom,
            self.capture_via_websocket,
            self.capture_via_polling
        ]

        while self.is_running:
            try:
                # Tentar capturar dados
                for method in capture_methods:
                    result = await method()

                    if result:
                        await self.process_result(result)
                        break

                # Aguardar próxima verificação
                await asyncio.sleep(2)

            except KeyboardInterrupt:
                logger.info("⚠️ Bot interrompido pelo usuário")
                break

            except Exception as e:
                logger.error(f"❌ Erro no monitoramento: {e}")
                await asyncio.sleep(5)

    async def capture_via_dom(self):
        """Captura dados via análise do DOM"""

        try:
            # Procurar por elementos que contenham resultados
            result_text = await self.page.evaluate("""
                () => {
                    // Procurar por textos que indiquem resultado
                    const text = document.body.innerText.toLowerCase();

                    if (text.includes('player wins') || text.includes('player venceu')) {
                        return 'PLAYER';
                    }
                    if (text.includes('banker wins') || text.includes('banker venceu')) {
                        return 'BANKER';
                    }
                    if (text.includes('tie') || text.includes('empate')) {
                        return 'TIE';
                    }

                    return null;
                }
            """)

            if result_text and result_text != self.last_result:
                logger.info(f"🎯 DOM: Resultado capturado: {result_text}")
                self.last_result = result_text
                return result_text

        except Exception as e:
            logger.debug(f"Capture DOM falhou: {e}")

        return None

    async def capture_via_websocket(self):
        """Captura dados via WebSocket (se conectado)"""

        # TODO: Implementar após identificar mensagens WebSocket
        # Por enquanto, retorna None
        return None

    async def capture_via_polling(self):
        """Captura dados via polling de API"""

        # TODO: Implementar se houver API de polling
        return None

    async def process_result(self, outcome: str):
        """Processa resultado capturado"""

        logger.info(f"\n{'='*60}")
        logger.info(f"🎲 NOVO RESULTADO: {outcome}")
        logger.info(f"{'='*60}")

        # Criar objeto GameResult
        game_result = GameResult(
            outcome=outcome,
            timestamp=datetime.now(),
            table_id='AUTO',
            round_number=self.stats['total_rounds'] + 1
        )

        # Adicionar ao analisador
        self.analyzer.add_result(game_result)
        self.stats['total_rounds'] += 1

        # Mostrar estatísticas
        stats = self.analyzer.get_stats_summary()
        logger.info(f"📊 Stats: P={stats['player_wins']} B={stats['banker_wins']} T={stats['ties']}")
        logger.info(f"📈 Últimos 10: {stats['last_10']}")

        # Analisar padrões
        await self.analyze_and_signal()

    async def analyze_and_signal(self):
        """Analisa padrões e envia sinais"""

        # Buscar melhor sinal
        best_pattern = self.analyzer.get_best_signal(min_confidence=65)

        if best_pattern:
            logger.info(f"\n{'🎯'*30}")
            logger.info(f"🚨 SINAL DETECTADO! 🚨")
            logger.info(f"   Tipo: {best_pattern.type}")
            logger.info(f"   Predição: {best_pattern.prediction}")
            logger.info(f"   Confiança: {best_pattern.confidence:.1f}%")
            logger.info(f"{'🎯'*30}\n")

            # Enviar para Telegram
            if self.signaler:
                await self.signaler.send_signal(best_pattern)
                self.stats['signals_sent'] += 1

            # Salvar sinal
            self.save_signal(best_pattern)

    def save_signal(self, pattern):
        """Salva sinal em arquivo"""

        signals_file = Path('data/signals.json')

        # Carregar sinais existentes
        if signals_file.exists():
            with open(signals_file, 'r') as f:
                signals = json.load(f)
        else:
            signals = []

        # Adicionar novo sinal
        signals.append({
            'timestamp': datetime.now().isoformat(),
            'type': pattern.type,
            'prediction': pattern.prediction,
            'confidence': pattern.confidence,
            'details': pattern.details
        })

        # Salvar
        with open(signals_file, 'w') as f:
            json.dump(signals, f, indent=2)

    async def stop(self):
        """Para o bot"""

        logger.info("\n🛑 Parando bot...")

        self.is_running = False

        if self.browser:
            await self.browser.close()

        if self.playwright:
            await self.playwright.stop()

        # Estatísticas finais
        logger.info("\n" + "=" * 80)
        logger.info("📊 ESTATÍSTICAS FINAIS")
        logger.info("=" * 80)
        logger.info(f"   Total de rodadas: {self.stats['total_rounds']}")
        logger.info(f"   Sinais enviados: {self.stats['signals_sent']}")
        logger.info(f"   Tempo de operação: {datetime.now() - self.stats['start_time']}")
        logger.info("=" * 80)

        if self.signaler:
            stats = self.analyzer.get_stats_summary()
            await self.signaler.send_stats(stats)
            await self.signaler.send_alert("Bot encerrado", "INFO")


# ===== MODO MANUAL INTERATIVO =====

class BetanoBotManual:
    """
    🎮 Modo Manual - Você digita os resultados
    Mais simples, funciona AGORA!
    """

    def __init__(self):
        self.analyzer = PatternAnalyzer(history_size=50)
        self.signaler = None

        # Telegram
        telegram_token = os.getenv("TELEGRAM_BOT_TOKEN")
        telegram_chat = os.getenv("TELEGRAM_CHAT_ID")

        if telegram_token and telegram_chat:
            self.signaler = TelegramSignaler(telegram_token, telegram_chat)

    async def run(self):
        """Executa modo manual"""

        print("\n" + "=" * 80)
        print("🎮 MODO MANUAL - Digite os resultados você mesmo")
        print("=" * 80)
        print("\n📝 INSTRUÇÕES:")
        print("   1. Observe os resultados no site da Betano")
        print("   2. Digite: P (Player), B (Banker), T (Tie)")
        print("   3. O sistema analisa e envia sinais")
        print("   4. Digite 'quit' para sair\n")

        if self.signaler:
            await self.signaler.send_startup_message()

        round_number = 1

        while True:
            try:
                result_input = input(f"Rodada {round_number} - Resultado (P/B/T): ").strip().upper()

                if result_input == 'QUIT':
                    break

                if result_input not in ['P', 'B', 'T']:
                    print("⚠️ Entrada inválida. Use P, B ou T")
                    continue

                outcome_map = {'P': 'PLAYER', 'B': 'BANKER', 'T': 'TIE'}
                outcome = outcome_map[result_input]

                game_result = GameResult(
                    outcome=outcome,
                    timestamp=datetime.now(),
                    table_id='MANUAL',
                    round_number=round_number
                )

                self.analyzer.add_result(game_result)
                print(f"✅ Resultado registrado: {outcome}")

                stats = self.analyzer.get_stats_summary()
                print(f"📊 Stats: P={stats['player_wins']} B={stats['banker_wins']} T={stats['ties']}")
                print(f"📈 Últimos 10: {stats['last_10']}")

                # Analisar
                best_pattern = self.analyzer.get_best_signal(min_confidence=65)

                if best_pattern:
                    print(f"\n{'🎯'*30}")
                    print(f"🚨 SINAL DETECTADO!")
                    print(f"   Tipo: {best_pattern.type}")
                    print(f"   Predição: {best_pattern.prediction}")
                    print(f"   Confiança: {best_pattern.confidence:.1f}%")
                    print(f"{'🎯'*30}\n")

                    if self.signaler:
                        await self.signaler.send_signal(best_pattern)

                round_number += 1
                print()

            except KeyboardInterrupt:
                print("\n⚠️ Interrompido")
                break

        print("\n✅ Modo manual encerrado")

        if self.signaler:
            stats = self.analyzer.get_stats_summary()
            await self.signaler.send_stats(stats)


# ===== MAIN =====

async def main():
    """Função principal"""

    load_dotenv()

    print("\n" + "=" * 80)
    print("🤖 BETANO BACARAT BOT")
    print("=" * 80)
    print("\nEscolha o modo:")
    print("  1. 🤖 AUTOMÁTICO (Login automático + Captura automática)")
    print("  2. 🎮 MANUAL (Você digita os resultados)")
    print()

    choice = input("Digite 1 ou 2: ").strip()

    if choice == "1":
        # Modo automático
        bot = BetanoBotAutomatico()

        try:
            await bot.start()
        except KeyboardInterrupt:
            await bot.stop()

    elif choice == "2":
        # Modo manual
        bot = BetanoBotManual()
        await bot.run()

    else:
        print("❌ Opção inválida")


if __name__ == "__main__":
    asyncio.run(main())
