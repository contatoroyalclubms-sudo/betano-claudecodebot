"""
Scraper REAL e FUNCIONAL para Betano Bacarat
Foco em FUNCIONAR, não em complexidade
"""

import asyncio
import logging
from datetime import datetime
from typing import Dict, List, Optional
from playwright.async_api import async_playwright, Page, Browser
import json

logger = logging.getLogger(__name__)


class BetanoScraper:
    """
    Scraper otimizado para Betano com anti-detecção
    """

    def __init__(self, url: str):
        self.url = url
        self.browser: Optional[Browser] = None
        self.page: Optional[Page] = None
        self.playwright = None
        self.is_running = False

    async def start(self):
        """Inicializa o navegador com stealth"""

        logger.info("🚀 Iniciando navegador stealth...")

        self.playwright = await async_playwright().start()

        # Configuração anti-detecção REAL
        self.browser = await self.playwright.chromium.launch(
            headless=False,  # Melhor começar visível
            args=[
                '--disable-blink-features=AutomationControlled',
                '--disable-dev-shm-usage',
                '--no-sandbox',
                '--disable-setuid-sandbox',
                '--disable-web-security',
                '--disable-features=IsolateOrigins,site-per-process',
                '--window-size=1920,1080',
            ]
        )

        # Contexto com configurações brasileiras
        context = await self.browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            locale='pt-BR',
            timezone_id='America/Sao_Paulo',
            geolocation={'latitude': -23.5505, 'longitude': -46.6333},
            permissions=['geolocation'],
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
        )

        # Script anti-detecção
        await context.add_init_script("""
            // Remove webdriver flag
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            });

            // Chrome object
            window.chrome = {
                runtime: {},
                loadTimes: function() {},
                csi: function() {},
                app: {}
            };

            // Permissions
            const originalQuery = window.navigator.permissions.query;
            window.navigator.permissions.query = (parameters) => (
                parameters.name === 'notifications' ?
                    Promise.resolve({ state: Notification.permission }) :
                    originalQuery(parameters)
            );

            // Languages
            Object.defineProperty(navigator, 'languages', {
                get: () => ['pt-BR', 'pt', 'en-US', 'en']
            });
        """)

        self.page = await context.new_page()

        # Navegar para a página
        logger.info(f"📡 Navegando para {self.url}")

        try:
            await self.page.goto(self.url, wait_until='networkidle', timeout=30000)
            await asyncio.sleep(3)  # Esperar página carregar

            logger.info("✅ Página carregada com sucesso!")
            self.is_running = True

        except Exception as e:
            logger.error(f"❌ Erro ao carregar página: {e}")
            raise

    async def wait_for_game_data(self):
        """Espera os elementos do jogo carregarem"""

        logger.info("⏳ Aguardando elementos do jogo...")

        # Estratégias múltiplas para encontrar dados
        selectors = [
            # Possíveis seletores para resultados
            '[class*="result"]',
            '[class*="history"]',
            '[class*="road"]',
            '[class*="bead"]',
            '[class*="score"]',
            '[data-role="game-history"]',
            'canvas',  # Muitos jogos usam canvas
        ]

        for selector in selectors:
            try:
                await self.page.wait_for_selector(selector, timeout=5000)
                logger.info(f"✅ Encontrado: {selector}")
                return selector
            except:
                continue

        logger.warning("⚠️ Nenhum seletor padrão encontrado. Análise manual necessária.")
        return None

    async def capture_screenshot(self, name: str = "debug"):
        """Captura screenshot para debug"""

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        path = f"data/{name}_{timestamp}.png"

        await self.page.screenshot(path=path, full_page=True)
        logger.info(f"📸 Screenshot salvo: {path}")

        return path

    async def get_page_structure(self) -> Dict:
        """Analisa estrutura da página para identificar elementos"""

        logger.info("🔍 Analisando estrutura da página...")

        # Extrair todas as classes e IDs da página
        structure = await self.page.evaluate("""
            () => {
                const elements = document.querySelectorAll('*');
                const classes = new Set();
                const ids = new Set();
                const dataAttrs = new Set();

                elements.forEach(el => {
                    // Classes
                    if (el.className && typeof el.className === 'string') {
                        el.className.split(' ').forEach(c => {
                            if (c.includes('game') || c.includes('result') ||
                                c.includes('history') || c.includes('road') ||
                                c.includes('bacarat') || c.includes('baccarat') ||
                                c.includes('banker') || c.includes('player')) {
                                classes.add(c);
                            }
                        });
                    }

                    // IDs
                    if (el.id) {
                        if (el.id.includes('game') || el.id.includes('result') ||
                            el.id.includes('history') || el.id.includes('bacarat')) {
                            ids.add(el.id);
                        }
                    }

                    // Data attributes
                    Array.from(el.attributes).forEach(attr => {
                        if (attr.name.startsWith('data-')) {
                            dataAttrs.add(attr.name);
                        }
                    });
                });

                return {
                    classes: Array.from(classes),
                    ids: Array.from(ids),
                    dataAttrs: Array.from(dataAttrs),
                    canvasCount: document.querySelectorAll('canvas').length,
                    iframeCount: document.querySelectorAll('iframe').length
                };
            }
        """)

        logger.info(f"📊 Estrutura encontrada:")
        logger.info(f"  - Classes relevantes: {len(structure['classes'])}")
        logger.info(f"  - IDs relevantes: {len(structure['ids'])}")
        logger.info(f"  - Canvas elements: {structure['canvasCount']}")
        logger.info(f"  - IFrames: {structure['iframeCount']}")

        # Salvar estrutura para análise
        with open('data/page_structure.json', 'w', encoding='utf-8') as f:
            json.dump(structure, f, indent=2, ensure_ascii=False)

        return structure

    async def check_for_iframe(self) -> bool:
        """Verifica se o jogo está em iframe"""

        iframes = await self.page.query_selector_all('iframe')

        if iframes:
            logger.info(f"🔲 {len(iframes)} iframe(s) detectado(s)")

            for i, iframe in enumerate(iframes):
                src = await iframe.get_attribute('src')
                logger.info(f"  Iframe {i}: {src}")

            return True

        return False

    async def extract_game_results(self) -> List[Dict]:
        """
        Tenta extrair resultados do jogo
        Múltiplas estratégias
        """

        results = []

        # Estratégia 1: Buscar por texto "Player" ou "Banker"
        try:
            text_content = await self.page.inner_text('body')

            # Procurar padrões de resultados
            if 'Player' in text_content or 'Banker' in text_content:
                logger.info("✅ Texto de resultados encontrado!")
                # Extrair usando regex ou parsing

        except Exception as e:
            logger.debug(f"Estratégia 1 falhou: {e}")

        # Estratégia 2: Interceptar requisições de rede
        # (Implementar listener de network)

        # Estratégia 3: Análise de Canvas via OCR
        # (Se necessário, implementar depois)

        return results

    async def listen_to_network(self):
        """Intercepta chamadas de rede para capturar dados"""

        async def handle_response(response):
            """Handler para respostas HTTP"""

            url = response.url

            # Filtrar apenas URLs relevantes
            if any(keyword in url.lower() for keyword in ['game', 'result', 'history', 'bacarat', 'api']):

                try:
                    # Tentar pegar JSON
                    if 'json' in response.headers.get('content-type', ''):
                        data = await response.json()

                        logger.info(f"📡 API CAPTURADA: {url}")
                        logger.info(f"📦 Dados: {json.dumps(data, indent=2)[:200]}...")

                        # Salvar para análise
                        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                        with open(f'data/api_response_{timestamp}.json', 'w') as f:
                            json.dump(data, f, indent=2)

                except Exception as e:
                    logger.debug(f"Não foi possível parsear resposta: {e}")

        self.page.on("response", handle_response)
        logger.info("👂 Escutando requisições de rede...")

    async def stop(self):
        """Para o scraper e fecha o navegador"""

        self.is_running = False

        if self.browser:
            await self.browser.close()

        if self.playwright:
            await self.playwright.stop()

        logger.info("🛑 Scraper finalizado")


async def test_scraper():
    """Função de teste"""

    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s [%(levelname)s] %(message)s'
    )

    scraper = BetanoScraper("https://www.betano.bet.br/casino/live/games/baccarat-a/1474/tables/")

    try:
        await scraper.start()

        # Capturar screenshot inicial
        await scraper.capture_screenshot("initial")

        # Analisar estrutura
        structure = await scraper.get_page_structure()

        # Verificar iframes
        has_iframe = await scraper.check_for_iframe()

        # Ativar listener de rede
        await scraper.listen_to_network()

        # Esperar elementos do jogo
        selector = await scraper.wait_for_game_data()

        # Aguardar para capturar dados
        logger.info("⏳ Aguardando 30 segundos para capturar dados...")
        await asyncio.sleep(30)

        # Screenshot final
        await scraper.capture_screenshot("final")

    except KeyboardInterrupt:
        logger.info("⚠️ Interrompido pelo usuário")

    finally:
        await scraper.stop()


if __name__ == "__main__":
    asyncio.run(test_scraper())
