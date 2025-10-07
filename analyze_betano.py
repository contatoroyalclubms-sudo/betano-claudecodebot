"""
ANÁLISE SEGURA DA PLATAFORMA BETANO
Engenharia reversa SEM CREDENCIAIS
"""

import asyncio
import logging
import json
from datetime import datetime
from playwright.async_api import async_playwright
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)

logger = logging.getLogger(__name__)


class BetanoReverseEngineer:
    """
    Análise técnica da plataforma Betano
    MÉTODOS SEGUROS - SEM LOGIN
    """

    def __init__(self):
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None
        self.data_dir = Path('data/analysis')
        self.data_dir.mkdir(parents=True, exist_ok=True)

        # Armazenar descobertas
        self.findings = {
            'network_requests': [],
            'websockets': [],
            'api_endpoints': [],
            'game_structure': {},
            'data_sources': []
        }

    async def start_browser(self):
        """Inicia navegador com stealth máximo"""

        logger.info("🚀 Iniciando navegador stealth...")

        self.playwright = await async_playwright().start()

        self.browser = await self.playwright.chromium.launch(
            headless=False,
            args=[
                '--disable-blink-features=AutomationControlled',
                '--disable-dev-shm-usage',
                '--no-sandbox',
                '--disable-web-security',
                '--disable-features=IsolateOrigins,site-per-process',
                '--window-size=1920,1080',
            ]
        )

        self.context = await self.browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            locale='pt-BR',
            timezone_id='America/Sao_Paulo',
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
        )

        # Scripts anti-detecção
        await self.context.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', {get: () => undefined});
            window.chrome = {runtime: {}, loadTimes: function() {}, csi: function() {}};
            Object.defineProperty(navigator, 'languages', {get: () => ['pt-BR', 'pt', 'en']});
        """)

        self.page = await self.context.new_page()

        # Listeners de rede
        await self.setup_network_listeners()

        logger.info("✅ Navegador pronto")

    async def setup_network_listeners(self):
        """Configura interceptadores de rede"""

        async def handle_request(request):
            """Captura requisições"""
            url = request.url

            # Filtrar apenas URLs relevantes
            keywords = ['game', 'baccarat', 'bacarat', 'api', 'result', 'history', 'live', 'casino']

            if any(kw in url.lower() for kw in keywords):
                logger.info(f"📤 REQUEST: {request.method} {url[:100]}")

                self.findings['network_requests'].append({
                    'method': request.method,
                    'url': url,
                    'timestamp': datetime.now().isoformat()
                })

        async def handle_response(response):
            """Captura respostas"""
            url = response.url

            keywords = ['game', 'baccarat', 'bacarat', 'api', 'result', 'history', 'live', 'casino']

            if any(kw in url.lower() for kw in keywords):
                try:
                    content_type = response.headers.get('content-type', '')

                    if 'json' in content_type:
                        try:
                            data = await response.json()

                            logger.info(f"📥 RESPONSE JSON: {url[:80]}")
                            logger.info(f"   Tamanho: {len(str(data))} chars")

                            # Salvar JSON
                            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
                            filename = self.data_dir / f"api_response_{timestamp}.json"

                            with open(filename, 'w', encoding='utf-8') as f:
                                json.dump({
                                    'url': url,
                                    'data': data,
                                    'timestamp': datetime.now().isoformat()
                                }, f, indent=2, ensure_ascii=False)

                            logger.info(f"   💾 Salvo: {filename.name}")

                            # Adicionar aos findings
                            self.findings['api_endpoints'].append({
                                'url': url,
                                'method': 'GET',
                                'data_preview': str(data)[:500]
                            })

                        except Exception as e:
                            logger.debug(f"   Não é JSON válido: {e}")

                except Exception as e:
                    logger.debug(f"Erro ao processar resposta: {e}")

        self.page.on("request", handle_request)
        self.page.on("response", handle_response)

        logger.info("👂 Listeners de rede ativados")

    async def analyze_bacarat_page(self, url: str):
        """Analisa página de Bacarat"""

        logger.info(f"\n{'='*80}")
        logger.info(f"🎯 ANALISANDO: {url}")
        logger.info(f"{'='*80}\n")

        try:
            # Navegar
            logger.info("🌐 Navegando para a página...")
            await self.page.goto(url, wait_until='networkidle', timeout=60000)

            # Screenshot inicial
            screenshot_path = self.data_dir / f"page_initial_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            await self.page.screenshot(path=screenshot_path, full_page=True)
            logger.info(f"📸 Screenshot: {screenshot_path.name}")

            # Aguardar carregamento
            logger.info("⏳ Aguardando 10s para capturar requisições...")
            await asyncio.sleep(10)

            # Analisar estrutura DOM
            logger.info("\n🔍 ANALISANDO ESTRUTURA DOM...")
            await self.analyze_dom_structure()

            # Procurar por iframes
            logger.info("\n🔲 PROCURANDO IFRAMES...")
            await self.find_iframes()

            # Procurar por WebSockets
            logger.info("\n🔌 PROCURANDO WEBSOCKETS...")
            await self.detect_websockets()

            # Procurar por Canvas (gráficos)
            logger.info("\n🎨 PROCURANDO CANVAS...")
            await self.find_canvas_elements()

            # Aguardar mais requisições
            logger.info("\n⏳ Aguardando mais 20s para monitorar...")
            await asyncio.sleep(20)

            # Screenshot final
            screenshot_path = self.data_dir / f"page_final_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            await self.page.screenshot(path=screenshot_path, full_page=True)
            logger.info(f"📸 Screenshot final: {screenshot_path.name}")

        except Exception as e:
            logger.error(f"❌ Erro na análise: {e}")

    async def analyze_dom_structure(self):
        """Analisa estrutura do DOM"""

        structure = await self.page.evaluate("""
            () => {
                const classes = new Set();
                const ids = new Set();
                const dataAttrs = new Set();
                const elements = document.querySelectorAll('*');

                const keywords = ['game', 'result', 'history', 'road', 'bead', 'score',
                                'bacara', 'baccarat', 'player', 'banker', 'tie', 'live'];

                elements.forEach(el => {
                    // Classes
                    if (el.className && typeof el.className === 'string') {
                        el.className.split(' ').forEach(c => {
                            if (keywords.some(kw => c.toLowerCase().includes(kw))) {
                                classes.add(c);
                            }
                        });
                    }

                    // IDs
                    if (el.id && keywords.some(kw => el.id.toLowerCase().includes(kw))) {
                        ids.add(el.id);
                    }

                    // Data attributes
                    Array.from(el.attributes).forEach(attr => {
                        if (attr.name.startsWith('data-') &&
                            keywords.some(kw => attr.name.toLowerCase().includes(kw))) {
                            dataAttrs.add(attr.name);
                        }
                    });
                });

                return {
                    classes: Array.from(classes),
                    ids: Array.from(ids),
                    dataAttrs: Array.from(dataAttrs),
                    totalElements: elements.length
                };
            }
        """)

        logger.info(f"   📊 Total de elementos: {structure['totalElements']}")
        logger.info(f"   🏷️  Classes relevantes: {len(structure['classes'])}")
        logger.info(f"   🆔 IDs relevantes: {len(structure['ids'])}")
        logger.info(f"   📌 Data attributes: {len(structure['dataAttrs'])}")

        if structure['classes']:
            logger.info(f"\n   Classes encontradas:")
            for cls in structure['classes'][:10]:
                logger.info(f"      - {cls}")

        self.findings['game_structure']['dom'] = structure

        # Salvar
        with open(self.data_dir / 'dom_structure.json', 'w', encoding='utf-8') as f:
            json.dump(structure, f, indent=2, ensure_ascii=False)

    async def find_iframes(self):
        """Procura e analisa iframes"""

        iframes = await self.page.query_selector_all('iframe')

        logger.info(f"   🔲 {len(iframes)} iframe(s) encontrado(s)")

        iframe_data = []

        for i, iframe in enumerate(iframes):
            src = await iframe.get_attribute('src')
            id_attr = await iframe.get_attribute('id')
            class_attr = await iframe.get_attribute('class')

            info = {
                'index': i,
                'src': src,
                'id': id_attr,
                'class': class_attr
            }

            iframe_data.append(info)

            logger.info(f"\n   Iframe {i}:")
            logger.info(f"      Src: {src}")
            logger.info(f"      ID: {id_attr}")
            logger.info(f"      Class: {class_attr}")

        self.findings['game_structure']['iframes'] = iframe_data

    async def detect_websockets(self):
        """Tenta detectar WebSockets"""

        ws_info = await self.page.evaluate("""
            () => {
                return {
                    webSocketSupport: 'WebSocket' in window,
                    activeConnections: window.WebSocket ? 'Possível' : 'Não'
                };
            }
        """)

        logger.info(f"   🔌 WebSocket suportado: {ws_info['webSocketSupport']}")

        self.findings['game_structure']['websockets'] = ws_info

    async def find_canvas_elements(self):
        """Procura elementos canvas"""

        canvas_info = await self.page.evaluate("""
            () => {
                const canvases = document.querySelectorAll('canvas');
                return Array.from(canvases).map((c, i) => ({
                    index: i,
                    width: c.width,
                    height: c.height,
                    id: c.id,
                    class: c.className
                }));
            }
        """)

        logger.info(f"   🎨 {len(canvas_info)} canvas encontrado(s)")

        for canvas in canvas_info:
            logger.info(f"\n   Canvas {canvas['index']}:")
            logger.info(f"      Tamanho: {canvas['width']}x{canvas['height']}")
            logger.info(f"      ID: {canvas['id']}")

        self.findings['game_structure']['canvas'] = canvas_info

    async def generate_report(self):
        """Gera relatório final"""

        logger.info(f"\n{'='*80}")
        logger.info("📋 GERANDO RELATÓRIO FINAL")
        logger.info(f"{'='*80}\n")

        report = {
            'timestamp': datetime.now().isoformat(),
            'findings': self.findings,
            'summary': {
                'total_requests': len(self.findings['network_requests']),
                'api_endpoints': len(self.findings['api_endpoints']),
                'iframes_found': len(self.findings['game_structure'].get('iframes', [])),
                'canvas_elements': len(self.findings['game_structure'].get('canvas', []))
            }
        }

        # Salvar relatório
        report_path = self.data_dir / f"analysis_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

        with open(report_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)

        logger.info(f"📄 Relatório salvo: {report_path}")

        # Exibir sumário
        logger.info(f"\n{'='*80}")
        logger.info("📊 SUMÁRIO DA ANÁLISE")
        logger.info(f"{'='*80}")
        logger.info(f"   🌐 Requisições capturadas: {report['summary']['total_requests']}")
        logger.info(f"   🔗 API endpoints: {report['summary']['api_endpoints']}")
        logger.info(f"   🔲 IFrames: {report['summary']['iframes_found']}")
        logger.info(f"   🎨 Canvas: {report['summary']['canvas_elements']}")
        logger.info(f"{'='*80}\n")

        # Recomendações
        self.print_recommendations()

    def print_recommendations(self):
        """Imprime recomendações baseadas na análise"""

        logger.info("\n💡 RECOMENDAÇÕES:")

        if len(self.findings['api_endpoints']) > 0:
            logger.info("\n   ✅ APIs ENCONTRADAS!")
            logger.info("      → Verifique os arquivos JSON salvos em data/analysis/")
            logger.info("      → Analise a estrutura dos dados")
            logger.info("      → Implemente parser para extrair resultados")

        if len(self.findings['game_structure'].get('iframes', [])) > 0:
            logger.info("\n   ✅ IFRAMES DETECTADOS!")
            logger.info("      → O jogo pode estar em iframe")
            logger.info("      → Será necessário acessar o contexto do iframe")
            logger.info("      → Use: frame = page.frame(...)")

        if len(self.findings['game_structure'].get('canvas', [])) > 0:
            logger.info("\n   ✅ CANVAS ENCONTRADOS!")
            logger.info("      → Gráficos renderizados em canvas")
            logger.info("      → Considere OCR se necessário")
            logger.info("      → Ou busque dados antes da renderização")

        if len(self.findings['network_requests']) > 10:
            logger.info("\n   ✅ MUITAS REQUISIÇÕES CAPTURADAS!")
            logger.info("      → Analise padrões de requisições")
            logger.info("      → Identifique polling vs websocket")
            logger.info("      → Replique as requisições importantes")

    async def close(self):
        """Fecha navegador"""

        if self.browser:
            await self.browser.close()

        if self.playwright:
            await self.playwright.stop()


async def main():
    """Função principal"""

    analyzer = BetanoReverseEngineer()

    try:
        # Iniciar navegador
        await analyzer.start_browser()

        # Analisar página de Bacarat (SEM LOGIN!)
        await analyzer.analyze_bacarat_page(
            "https://www.betano.bet.br/casino/live/games/baccarat-a/1474/tables/"
        )

        # Gerar relatório
        await analyzer.generate_report()

        # Aguardar input do usuário
        logger.info("\n✅ ANÁLISE CONCLUÍDA!")
        logger.info("📂 Verifique a pasta data/analysis/ para todos os arquivos")
        logger.info("\nPressione ENTER para fechar...")

        await asyncio.sleep(10)  # Dar tempo para review

    except KeyboardInterrupt:
        logger.info("\n⚠️ Análise interrompida pelo usuário")

    except Exception as e:
        logger.error(f"\n❌ Erro: {e}", exc_info=True)

    finally:
        await analyzer.close()


if __name__ == "__main__":
    asyncio.run(main())
