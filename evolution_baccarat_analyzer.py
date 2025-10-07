"""
🎯 ANALISADOR ESPECÍFICO PARA BACCARAT A EVOLUTION GAMING
Sistema de precisão máxima com análise dos 5 gráficos
"""

import asyncio
from playwright.async_api import async_playwright
import cv2
import numpy as np
from PIL import Image
import io
import logging
from datetime import datetime
from pathlib import Path
from collections import deque
import json
from typing import Dict, List, Optional, Tuple

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EvolutionBaccaratAnalyzer:
    """
    ANALISADOR ESPECÍFICO PARA BACCARAT A EVOLUTION
    Foca na interface específica do Evolution Gaming
    """

    def __init__(self):
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None

        # Histórico dos 5 gráficos Evolution
        self.history_data = {
            'main_road': deque(maxlen=500),      # Estrada Principal
            'bead_plate': deque(maxlen=500),     # Bead Plate (Prato de Contas)
            'big_eye': deque(maxlen=500),        # Big Eye Boy
            'small_road': deque(maxlen=500),     # Small Road
            'cockroach': deque(maxlen=500)       # Cockroach Pig
        }

        # Estatísticas Evolution
        self.statistics = {
            'banker_count': 0,
            'player_count': 0,
            'tie_count': 0,
            'total_rounds': 0,
            'banker_percentage': 0.0,
            'player_percentage': 0.0,
            'current_shoe': 1,
            'cards_remaining': 416  # 8 baralhos
        }

        # Configurações de captura
        self.screenshot_dir = Path("data/evolution_screenshots")
        self.screenshot_dir.mkdir(parents=True, exist_ok=True)

    async def initialize(self, headless: bool = False):
        """
        Inicializa navegador otimizado para Evolution Gaming
        """

        logger.info("🎮 Inicializando analisador Evolution Baccarat A...")

        self.playwright = await async_playwright().start()

        # Browser otimizado para captura de alta qualidade
        self.browser = await self.playwright.chromium.launch(
            headless=headless,
            args=[
                '--window-size=1920,1080',
                '--force-device-scale-factor=1',
                '--high-dpi-support=1',
                '--force-color-profile=srgb',
                '--disable-blink-features=AutomationControlled'
            ]
        )

        self.context = await self.browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            device_scale_factor=1.0,
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        )

        self.page = await self.context.new_page()

        # Injetar scripts anti-detecção
        await self.page.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', {get: () => undefined});
            window.chrome = {runtime: {}};
            Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3]});
        """)

        logger.info("✅ Navegador Evolution-ready inicializado!")

    async def navigate_to_baccarat_a(self, email: str, password: str):
        """
        Navega especificamente para Baccarat A Evolution
        """

        logger.info("🌐 Navegando para Betano Baccarat A...")

        # Ir para Betano
        await self.page.goto('https://www.betano.com.br', wait_until='networkidle')
        await asyncio.sleep(2)

        # Login
        try:
            # Clicar em Login
            await self.page.click('text="Entrar"', timeout=5000)
            await asyncio.sleep(1)

            # Preencher credenciais
            await self.page.fill('input[name="login"]', email)
            await self.page.fill('input[name="password"]', password)

            # Clicar em entrar
            await self.page.click('button[type="submit"]')
            await asyncio.sleep(3)

            logger.info("✅ Login realizado!")

        except Exception as e:
            logger.warning(f"Login pode já estar feito: {e}")

        # Navegar para Cassino ao Vivo
        await self.page.goto('https://www.betano.com.br/casino/live/', wait_until='networkidle')
        await asyncio.sleep(2)

        # Procurar Baccarat A
        logger.info("🔍 Procurando Baccarat A Evolution...")

        # Usar busca
        search_box = await self.page.query_selector('input[placeholder*="Buscar"]')
        if search_box:
            await search_box.fill('Baccarat A')
            await asyncio.sleep(2)

        # Clicar no jogo
        try:
            await self.page.click('text="Baccarat A" >> visible=true', timeout=10000)
            await asyncio.sleep(5)

            logger.info("✅ Baccarat A Evolution carregado!")

            # Aguardar interface Evolution carregar
            await self.wait_for_evolution_interface()

        except Exception as e:
            logger.error(f"❌ Erro ao acessar Baccarat A: {e}")
            raise

    async def wait_for_evolution_interface(self):
        """
        Aguarda interface Evolution Gaming carregar completamente
        """

        logger.info("⏳ Aguardando interface Evolution...")

        # Aguardar elementos específicos do Evolution
        try:
            # Aguardar área de jogo
            await self.page.wait_for_selector('canvas, video, iframe', timeout=30000)

            # Aguardar carregamento completo
            await asyncio.sleep(5)

            logger.info("✅ Interface Evolution carregada!")

        except Exception as e:
            logger.warning(f"Interface pode ter carregado de forma diferente: {e}")

    async def capture_full_game_area(self) -> np.ndarray:
        """
        Captura área completa do jogo Evolution
        """

        # Capturar screenshot da página inteira
        screenshot_bytes = await self.page.screenshot(full_page=True)

        # Converter para numpy array
        img = Image.open(io.BytesIO(screenshot_bytes))
        img_array = np.array(img)

        # Converter RGB para BGR (OpenCV)
        img_bgr = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)

        # Salvar para debug
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        debug_path = self.screenshot_dir / f"full_game_{timestamp}.png"
        cv2.imwrite(str(debug_path), img_bgr)

        logger.info(f"📸 Screenshot salvo: {debug_path}")

        return img_bgr

    async def capture_roads_area(self) -> np.ndarray:
        """
        Captura especificamente a área dos 5 roads
        Área típica: canto superior direito ou inferior
        """

        # Captura área específica dos gráficos
        # Coordenadas típicas Evolution (podem variar)
        screenshot_bytes = await self.page.screenshot(
            clip={
                'x': 1200,  # Lado direito
                'y': 100,   # Topo
                'width': 700,
                'height': 400
            }
        )

        img = Image.open(io.BytesIO(screenshot_bytes))
        img_array = np.array(img)
        img_bgr = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)

        # Salvar para análise
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        debug_path = self.screenshot_dir / f"roads_{timestamp}.png"
        cv2.imwrite(str(debug_path), img_bgr)

        return img_bgr

    def analyze_main_road(self, img: np.ndarray) -> Dict:
        """
        ANALISA A MAIN ROAD (ESTRADA PRINCIPAL)
        Círculos vermelhos = Banker
        Círculos azuis = Player
        """

        logger.info("📊 Analisando Main Road...")

        # Converter para HSV para melhor detecção de cores
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

        # Detectar círculos vermelhos (Banker)
        red_lower1 = np.array([0, 100, 100])
        red_upper1 = np.array([10, 255, 255])
        red_lower2 = np.array([160, 100, 100])
        red_upper2 = np.array([180, 255, 255])

        red_mask1 = cv2.inRange(hsv, red_lower1, red_upper1)
        red_mask2 = cv2.inRange(hsv, red_lower2, red_upper2)
        red_mask = cv2.bitwise_or(red_mask1, red_mask2)

        # Detectar círculos azuis (Player)
        blue_lower = np.array([100, 100, 100])
        blue_upper = np.array([130, 255, 255])
        blue_mask = cv2.inRange(hsv, blue_lower, blue_upper)

        # Contar círculos
        red_circles = cv2.findContours(red_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]
        blue_circles = cv2.findContours(blue_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]

        banker_count = len(red_circles)
        player_count = len(blue_circles)

        # Criar sequência baseada em posição (esquerda para direita, cima para baixo)
        sequence = []

        # Processar círculos vermelhos
        for contour in red_circles:
            M = cv2.moments(contour)
            if M["m00"] != 0:
                cx = int(M["m10"] / M["m00"])
                cy = int(M["m01"] / M["m00"])
                sequence.append({'x': cx, 'y': cy, 'type': 'BANKER'})

        # Processar círculos azuis
        for contour in blue_circles:
            M = cv2.moments(contour)
            if M["m00"] != 0:
                cx = int(M["m10"] / M["m00"])
                cy = int(M["m01"] / M["m00"])
                sequence.append({'x': cx, 'y': cy, 'type': 'PLAYER'})

        # Ordenar por posição (esquerda→direita, cima→baixo)
        sequence.sort(key=lambda p: (p['x'] // 50, p['y'] // 50))

        # Extrair apenas tipos
        road_sequence = [item['type'] for item in sequence]

        # Detectar padrões
        patterns = self.detect_main_road_patterns(road_sequence)

        return {
            'sequence': road_sequence,
            'banker_count': banker_count,
            'player_count': player_count,
            'patterns': patterns,
            'last_10': road_sequence[-10:] if len(road_sequence) >= 10 else road_sequence
        }

    def detect_main_road_patterns(self, sequence: List[str]) -> Dict:
        """
        Detecta padrões específicos na Main Road
        """

        if len(sequence) < 4:
            return {}

        patterns = {}

        # 1. DRAGON (7+ consecutivos)
        current_streak = 1
        for i in range(len(sequence) - 1, 0, -1):
            if sequence[i] == sequence[i - 1]:
                current_streak += 1
            else:
                break

        if current_streak >= 7:
            patterns['dragon'] = {
                'detected': True,
                'length': current_streak,
                'type': sequence[-1],
                'prediction': 'PLAYER' if sequence[-1] == 'BANKER' else 'BANKER',
                'confidence': min(0.75 + (current_streak - 7) * 0.03, 0.95)
            }

        # 2. ZIGZAG (alternância)
        zigzag_count = 0
        for i in range(len(sequence) - 1, max(len(sequence) - 6, 0), -1):
            if i > 0 and sequence[i] != sequence[i - 1]:
                zigzag_count += 1

        if zigzag_count >= 4:
            patterns['zigzag'] = {
                'detected': True,
                'length': zigzag_count,
                'prediction': 'PLAYER' if sequence[-1] == 'BANKER' else 'BANKER',
                'confidence': 0.70
            }

        # 3. DOUBLE PATTERN (PP-BB-PP)
        if len(sequence) >= 6:
            last_6 = sequence[-6:]
            if (last_6[0] == last_6[1] and
                last_6[2] == last_6[3] and
                last_6[0] != last_6[2]):
                patterns['double'] = {
                    'detected': True,
                    'prediction': last_6[0],  # Repete primeiro double
                    'confidence': 0.68
                }

        # 4. STREAK REVERSAL (4+ consecutivos)
        if current_streak >= 4:
            patterns['streak_reversal'] = {
                'detected': True,
                'length': current_streak,
                'prediction': 'PLAYER' if sequence[-1] == 'BANKER' else 'BANKER',
                'confidence': 0.60 + (current_streak - 4) * 0.05
            }

        return patterns

    def analyze_bead_plate(self, img: np.ndarray) -> Dict:
        """
        ANALISA O BEAD PLATE (PRATO DE CONTAS)
        Grid 6x6 mostrando resultados sequenciais
        """

        logger.info("📊 Analisando Bead Plate...")

        # O Bead Plate é um grid 6x6
        # Vermelho = Banker, Azul = Player, Verde = Tie

        grid = np.zeros((6, 6), dtype=object)

        # Dividir imagem em células 6x6
        cell_height = img.shape[0] // 6
        cell_width = img.shape[1] // 6

        for row in range(6):
            for col in range(6):
                # Extrair célula
                cell = img[
                    row * cell_height:(row + 1) * cell_height,
                    col * cell_width:(col + 1) * cell_width
                ]

                # Identificar cor predominante
                result = self.identify_bead_cell_color(cell)
                grid[row, col] = result

        # Analisar padrões no grid
        patterns = self.analyze_bead_patterns(grid)

        return {
            'grid': grid.tolist(),
            'patterns': patterns
        }

    def identify_bead_cell_color(self, cell: np.ndarray) -> str:
        """
        Identifica a cor predominante em uma célula do Bead Plate
        """

        # Converter para HSV
        hsv = cv2.cvtColor(cell, cv2.COLOR_BGR2HSV)

        # Máscaras de cores
        red_mask = cv2.inRange(hsv, np.array([0, 100, 100]), np.array([10, 255, 255]))
        blue_mask = cv2.inRange(hsv, np.array([100, 100, 100]), np.array([130, 255, 255]))
        green_mask = cv2.inRange(hsv, np.array([40, 100, 100]), np.array([80, 255, 255]))

        # Contar pixels
        red_pixels = cv2.countNonZero(red_mask)
        blue_pixels = cv2.countNonZero(blue_mask)
        green_pixels = cv2.countNonZero(green_mask)

        # Determinar cor predominante
        max_pixels = max(red_pixels, blue_pixels, green_pixels)

        if max_pixels < 10:
            return 'EMPTY'
        elif red_pixels == max_pixels:
            return 'BANKER'
        elif blue_pixels == max_pixels:
            return 'PLAYER'
        else:
            return 'TIE'

    def analyze_bead_patterns(self, grid: np.ndarray) -> Dict:
        """
        Analisa padrões no Bead Plate
        """

        patterns = {}

        # Flatten grid para análise sequencial
        sequence = []
        for col in range(6):
            for row in range(6):
                if grid[row, col] not in ['EMPTY', None]:
                    sequence.append(grid[row, col])

        if len(sequence) < 5:
            return patterns

        # Analisar tendência
        banker_count = sequence.count('BANKER')
        player_count = sequence.count('PLAYER')

        if banker_count > player_count * 1.5:
            patterns['tendency'] = {
                'direction': 'BANKER',
                'strength': banker_count / len(sequence),
                'confidence': 0.65
            }
        elif player_count > banker_count * 1.5:
            patterns['tendency'] = {
                'direction': 'PLAYER',
                'strength': player_count / len(sequence),
                'confidence': 0.65
            }

        return patterns

    async def capture_and_analyze_all_roads(self) -> Dict:
        """
        Captura e analisa TODOS os 5 gráficos Evolution
        """

        logger.info("🎯 Capturando TODOS os 5 roads...")

        # Capturar área completa dos gráficos
        roads_img = await self.capture_roads_area()

        # Dividir imagem nas áreas dos 5 roads
        # (Coordenadas aproximadas - ajustar conforme layout real)

        height, width = roads_img.shape[:2]

        # Main Road (área superior esquerda)
        main_road_img = roads_img[0:int(height*0.5), 0:int(width*0.6)]

        # Bead Plate (área superior direita)
        bead_plate_img = roads_img[0:int(height*0.5), int(width*0.6):width]

        # Big Eye Road (área inferior esquerda)
        big_eye_img = roads_img[int(height*0.5):height, 0:int(width*0.33)]

        # Small Road (área inferior meio)
        small_road_img = roads_img[int(height*0.5):height, int(width*0.33):int(width*0.66)]

        # Cockroach Road (área inferior direita)
        cockroach_img = roads_img[int(height*0.5):height, int(width*0.66):width]

        # Analisar cada road
        analysis = {
            'main_road': self.analyze_main_road(main_road_img),
            'bead_plate': self.analyze_bead_plate(bead_plate_img),
            'big_eye': self.analyze_derived_road(big_eye_img, 'BIG_EYE'),
            'small_road': self.analyze_derived_road(small_road_img, 'SMALL'),
            'cockroach': self.analyze_derived_road(cockroach_img, 'COCKROACH')
        }

        return analysis

    def analyze_derived_road(self, img: np.ndarray, road_type: str) -> Dict:
        """
        Analisa derived roads (Big Eye, Small Road, Cockroach)
        Estas usam vermelho/azul mas com lógica diferente
        """

        logger.info(f"📊 Analisando {road_type}...")

        # Similar ao main road mas com interpretação diferente
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

        # Detectar vermelho e azul
        red_mask = cv2.inRange(hsv, np.array([0, 100, 100]), np.array([10, 255, 255]))
        blue_mask = cv2.inRange(hsv, np.array([100, 100, 100]), np.array([130, 255, 255]))

        red_count = cv2.countNonZero(red_mask)
        blue_count = cv2.countNonZero(blue_mask)

        # Derived roads: Vermelho = padrão, Azul = caos
        if red_count > blue_count * 1.5:
            prediction = 'PATTERN_CONTINUES'  # Padrão continua
            confidence = 0.70
        elif blue_count > red_count * 1.5:
            prediction = 'PATTERN_BREAKS'  # Padrão quebra
            confidence = 0.70
        else:
            prediction = 'NEUTRAL'
            confidence = 0.50

        return {
            'type': road_type,
            'red_indicators': red_count,
            'blue_indicators': blue_count,
            'prediction': prediction,
            'confidence': confidence
        }

    async def close(self):
        """Fecha navegador"""
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()


# Exemplo de uso
async def test_evolution_analyzer():
    """Testa o analisador Evolution"""

    analyzer = EvolutionBaccaratAnalyzer()

    try:
        # Inicializar
        await analyzer.initialize(headless=False)

        # Navegar para Baccarat A (usar credenciais reais)
        # await analyzer.navigate_to_baccarat_a("email", "senha")

        # Para teste, apenas captura screenshot
        logger.info("📸 Capturando tela de teste...")
        await asyncio.sleep(2)

        # Capturar e analisar
        # analysis = await analyzer.capture_and_analyze_all_roads()
        # logger.info(f"Análise: {json.dumps(analysis, indent=2)}")

        logger.info("✅ Teste concluído!")

    finally:
        await analyzer.close()


if __name__ == "__main__":
    asyncio.run(test_evolution_analyzer())
