"""
Configurações do Sistema Betano Bacarat Analyzer
Simples, eficaz e configurável
"""

import os
from pathlib import Path

# Diretórios
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"

# Criar diretórios se não existirem
DATA_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

# ===== BETANO CONFIG =====
BETANO_URL = "https://www.betano.bet.br/casino/live/games/baccarat-a/1474/tables/"

# Timeout e delays (em segundos)
PAGE_LOAD_TIMEOUT = 60  # Aumentado para 60 segundos
SCRAPE_INTERVAL = 5  # Verificar a cada 5 segundos (mais conservador)
MAX_RETRIES = 5  # Mais tentativas

# ===== TELEGRAM CONFIG =====
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

# ===== ANÁLISE CONFIG =====
# Padrões para detectar
PATTERNS = {
    "STREAK_MIN": 3,  # Sequência mínima para alertar
    "ZIGZAG_MIN": 3,  # Mínimo de alternâncias
    "CONFIDENCE_THRESHOLD": 65,  # Confiança mínima para sinal (%)
}

# Gestão de banca
BANKROLL_CONFIG = {
    "INITIAL": 2000.00,  # ALTERADO PARA R$ 2.000,00
    "MAX_BET_PERCENT": 3.0,  # ALTERADO: Máximo 3% da banca (R$ 60,00)
    "MIN_BET_PERCENT": 1.0,  # ALTERADO: Mínimo 1% da banca (R$ 20,00)
    "STOP_LOSS_DAILY": -15.0,  # ALTERADO: Stop loss diário em %
    "TAKE_PROFIT_DAILY": 25.0,  # ALTERADO: Take profit diário em %
}

# ===== BROWSER CONFIG =====
BROWSER_CONFIG = {
    "headless": False,  # Mostrar navegador para debug
    "viewport": {"width": 1920, "height": 1080},
    "locale": "pt-BR",
    "timezone": "America/Sao_Paulo",
    "slow_mo": 1000,  # Adicionar delay entre ações
    "timeout": 60000,  # Timeout aumentado para 60 segundos
}

# ===== DATABASE CONFIG =====
DB_PATH = DATA_DIR / "betano_data.db"

# ===== LOGGING CONFIG =====
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s [%(levelname)s] %(message)s"
LOG_FILE = LOGS_DIR / "betano_analyzer.log"
