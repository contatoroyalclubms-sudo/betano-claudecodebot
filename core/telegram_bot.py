"""
Bot Telegram - Sinais Profissionais
Simples, claro e eficaz
"""

import logging
from datetime import datetime
from typing import Optional
from telegram import Bot, Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
import asyncio

logger = logging.getLogger(__name__)


class TelegramSignaler:
    """
    Bot Telegram para envio de sinais
    """

    def __init__(self, token: str, chat_id: str):
        self.token = token
        self.chat_id = chat_id
        self.bot = Bot(token=token)
        self.signal_count = 0
        self.win_count = 0

    async def send_signal(self, pattern):
        """
        Envia sinal formatado
        """

        # Emoji baseado na confiança
        if pattern.confidence >= 75:
            emoji = "🔴"
            level = "ALTA"
        elif pattern.confidence >= 65:
            emoji = "🟡"
            level = "MÉDIA"
        else:
            emoji = "⚪"
            level = "BAIXA"

        # Formatar mensagem
        message = f"""
╔══════════════════════════╗
║   🎯 SINAL BACARAT      ║
╚══════════════════════════╝

{emoji} **ENTRADA: {pattern.prediction}**

📊 **ANÁLISE**
├─ Padrão: {pattern.type}
├─ Confiança: {pattern.confidence:.1f}%
├─ Nível: {level}

🔍 **DETALHES**
"""

        # Adicionar detalhes específicos do padrão
        for key, value in pattern.details.items():
            message += f"├─ {key.replace('_', ' ').title()}: {value}\n"

        message += f"""
⏰ **HORA**: {datetime.now().strftime('%H:%M:%S')}

💡 **RECOMENDAÇÃO**
├─ Stake: {'2-3%' if pattern.confidence >= 75 else '1-2%'} da banca
├─ Stop: Após 2 perdas consecutivas
└─ Take Profit: +30% do investido

━━━━━━━━━━━━━━━━━━━━━━━━
🤖 Betano Analyzer Pro v1.0
"""

        # Botões interativos
        keyboard = [
            [
                InlineKeyboardButton("✅ Confirmei", callback_data=f"confirm_{self.signal_count}"),
                InlineKeyboardButton("❌ Pulei", callback_data=f"skip_{self.signal_count}")
            ],
            [
                InlineKeyboardButton("📊 Estatísticas", callback_data="stats")
            ]
        ]

        reply_markup = InlineKeyboardMarkup(keyboard)

        try:
            await self.bot.send_message(
                chat_id=self.chat_id,
                text=message,
                parse_mode='Markdown',
                reply_markup=reply_markup
            )

            self.signal_count += 1
            logger.info(f"✅ Sinal enviado: {pattern.type} → {pattern.prediction}")

        except Exception as e:
            logger.error(f"❌ Erro ao enviar sinal: {e}")

    async def send_stats(self, stats: dict):
        """
        Envia estatísticas
        """

        win_rate = (self.win_count / self.signal_count * 100) if self.signal_count > 0 else 0

        message = f"""
📊 **ESTATÍSTICAS DO SISTEMA**

🎯 **SINAIS**
├─ Total enviado: {self.signal_count}
├─ Acertos: {self.win_count}
├─ Taxa de acerto: {win_rate:.1f}%

🎲 **HISTÓRICO DA MESA**
├─ Total de rodadas: {stats.get('total_rounds', 0)}
├─ Player: {stats.get('player_wins', 0)} ({stats.get('player_ratio', 0)}%)
├─ Banker: {stats.get('banker_wins', 0)} ({stats.get('banker_ratio', 0)}%)
├─ Empates: {stats.get('ties', 0)}

📈 **ÚLTIMOS 10 RESULTADOS**
{stats.get('last_10', 'N/A')}

⏰ {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}
"""

        try:
            await self.bot.send_message(
                chat_id=self.chat_id,
                text=message,
                parse_mode='Markdown'
            )

        except Exception as e:
            logger.error(f"❌ Erro ao enviar stats: {e}")

    async def send_alert(self, message: str, alert_type: str = "INFO"):
        """
        Envia alerta genérico
        """

        icons = {
            "INFO": "ℹ️",
            "WARNING": "⚠️",
            "ERROR": "❌",
            "SUCCESS": "✅"
        }

        icon = icons.get(alert_type, "📢")

        formatted = f"{icon} **{alert_type}**\n\n{message}"

        try:
            await self.bot.send_message(
                chat_id=self.chat_id,
                text=formatted,
                parse_mode='Markdown'
            )

        except Exception as e:
            logger.error(f"❌ Erro ao enviar alerta: {e}")

    async def send_startup_message(self):
        """
        Mensagem de inicialização
        """

        message = f"""
🚀 **SISTEMA INICIADO**

✅ Scraper ativo
✅ Analisador rodando
✅ Bot conectado

⏰ {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}

🎯 Aguardando padrões...
"""

        await self.send_alert(message, "SUCCESS")


class TelegramBot:
    """
    Bot completo com comandos interativos
    """

    def __init__(self, token: str):
        self.token = token
        self.app = Application.builder().token(token).build()
        self.signaler = None

    def setup_handlers(self):
        """Configura comandos do bot"""

        self.app.add_handler(CommandHandler("start", self.cmd_start))
        self.app.add_handler(CommandHandler("stats", self.cmd_stats))
        self.app.add_handler(CommandHandler("help", self.cmd_help))
        self.app.add_handler(CallbackQueryHandler(self.button_callback))

    async def cmd_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Comando /start"""

        message = """
🎯 **BEM-VINDO AO BETANO ANALYZER**

Sistema de análise inteligente para Bacarat.

**Comandos disponíveis:**
/stats - Ver estatísticas
/help - Ajuda

Você receberá sinais automáticos quando padrões forem detectados!
"""

        await update.message.reply_text(message, parse_mode='Markdown')

    async def cmd_stats(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Comando /stats"""

        if self.signaler:
            stats = {
                'total_rounds': 0,
                'player_wins': 0,
                'banker_wins': 0,
                'ties': 0,
                'last_10': 'N/A'
            }
            await self.signaler.send_stats(stats)

    async def cmd_help(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Comando /help"""

        message = """
📚 **AJUDA - BETANO ANALYZER**

**Como funciona:**

1️⃣ O sistema monitora mesas de Bacarat
2️⃣ Detecta padrões em tempo real
3️⃣ Envia sinais quando confiança ≥ 65%
4️⃣ Você decide se entra ou não

**Tipos de Padrão:**

🔄 **STREAK_REVERSAL**
- Sequência de 3+ do mesmo lado
- Sinal para reversão

⚡ **ZIGZAG**
- Alternância P-B-P-B
- Sinal para continuar alternando

🔀 **DOUBLE**
- Padrão PP-BB-PP-BB
- Sinal baseado no ciclo

📊 **STATISTICAL_REBALANCE**
- Desbalanceamento > 65%
- Sinal para reequilíbrio

**Gestão de Banca:**

✅ Use 1-3% da banca por sinal
✅ Stop após 2 perdas seguidas
✅ Take profit: +30% do investido
✅ Nunca persiga perdas

💡 **Dica:** Sinais com confiança 75%+ são prioritários!
"""

        await update.message.reply_text(message, parse_mode='Markdown')

    async def button_callback(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler para botões"""

        query = update.callback_query
        await query.answer()

        if query.data.startswith("confirm_"):
            await query.edit_message_text("✅ Entrada confirmada! Boa sorte! 🍀")

        elif query.data.startswith("skip_"):
            await query.edit_message_text("⏭️ Sinal ignorado")

        elif query.data == "stats":
            await self.cmd_stats(update, context)

    async def run(self):
        """Inicia o bot"""

        self.setup_handlers()

        logger.info("🤖 Bot Telegram iniciado")

        await self.app.initialize()
        await self.app.start()
        await self.app.updater.start_polling()


# ===== TESTE =====
if __name__ == "__main__":

    import os
    from dotenv import load_dotenv

    load_dotenv()

    logging.basicConfig(level=logging.INFO)

    TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

    if not TOKEN or not CHAT_ID:
        logger.error("❌ Configure TELEGRAM_BOT_TOKEN e TELEGRAM_CHAT_ID no .env")
        exit(1)

    async def test():
        signaler = TelegramSignaler(TOKEN, CHAT_ID)

        await signaler.send_startup_message()

        # Simular sinal
        from core.analyzer import Pattern

        pattern = Pattern(
            type="STREAK_REVERSAL",
            confidence=78.5,
            prediction="BANKER",
            details={
                'streak_length': 4,
                'streak_side': 'PLAYER',
                'last_10': 'PPPPBBPBPB'
            }
        )

        await signaler.send_signal(pattern)

    asyncio.run(test())
