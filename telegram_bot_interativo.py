"""
🤖 TELEGRAM BOT INTERATIVO COMPLETO
Controle total pelo Telegram!
"""

import asyncio
import logging
import json
from datetime import datetime, timedelta
from pathlib import Path
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes
import os
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TelegramBotInterativo:
    """Bot Telegram com comandos completos"""

    def __init__(self):
        self.token = os.getenv("TELEGRAM_BOT_TOKEN")
        self.data_file = Path("data/bot_data.json")
        self.signals_file = Path("data/signals.json")

        # Dados do bot
        self.data = self.load_data()

    def load_data(self):
        """Carrega dados persistentes"""
        if self.data_file.exists():
            with open(self.data_file, 'r') as f:
                return json.load(f)
        return {
            'bankroll_initial': 1000.0,
            'bankroll_current': 1000.0,
            'total_bets': 0,
            'wins': 0,
            'losses': 0,
            'total_profit': 0.0,
            'session_start': datetime.now().isoformat(),
            'signals_today': 0,
            'paused': False,
            'min_confidence': 65
        }

    def save_data(self):
        """Salva dados"""
        with open(self.data_file, 'w') as f:
            json.dump(self.data, f, indent=2)

    async def cmd_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Comando /start"""

        welcome = """
🤖 **BEM-VINDO AO BETANO ANALYZER PRO**

Sistema de análise inteligente para Bacarat!

📋 **COMANDOS DISPONÍVEIS:**

**📊 Informações:**
/stats - Estatísticas completas
/banca - Gerenciar bankroll
/ultimosinal - Último sinal enviado
/historico - Histórico de sinais

**⚙️ Configurações:**
/configurar - Ajustar preferências
/pausar - Pausar sinais
/retomar - Retomar sinais

**🎯 Análise:**
/analise - Análise atual
/padroes - Padrões detectados
/mesa - Status da mesa

**💰 Gestão:**
/lucro - Ver lucro/prejuízo
/roi - Calcular ROI
/meta - Ver metas

**❓ Ajuda:**
/help - Ajuda detalhada
/sobre - Sobre o bot

Digite um comando para começar! 🚀
        """

        await update.message.reply_text(welcome, parse_mode='Markdown')

    async def cmd_stats(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Comando /stats"""

        win_rate = (self.data['wins'] / self.data['total_bets'] * 100) if self.data['total_bets'] > 0 else 0

        stats = f"""
📊 **ESTATÍSTICAS COMPLETAS**

💰 **BANCA**
├─ Inicial: R$ {self.data['bankroll_initial']:.2f}
├─ Atual: R$ {self.data['bankroll_current']:.2f}
├─ Lucro: R$ {self.data['total_profit']:.2f}
└─ ROI: {(self.data['total_profit']/self.data['bankroll_initial']*100):.1f}%

🎯 **APOSTAS**
├─ Total: {self.data['total_bets']}
├─ Ganhas: {self.data['wins']} ✅
├─ Perdidas: {self.data['losses']} ❌
└─ Taxa acerto: {win_rate:.1f}%

📈 **HOJE**
├─ Sinais enviados: {self.data['signals_today']}
└─ Status: {'⏸️ PAUSADO' if self.data['paused'] else '▶️ ATIVO'}

⏱️ **SESSÃO**
Início: {datetime.fromisoformat(self.data['session_start']).strftime('%d/%m/%Y %H:%M')}
        """

        keyboard = [
            [InlineKeyboardButton("📊 Atualizar", callback_data='stats_refresh')],
            [InlineKeyboardButton("🔄 Resetar Stats", callback_data='stats_reset')]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await update.message.reply_text(stats, parse_mode='Markdown', reply_markup=reply_markup)

    async def cmd_banca(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Comando /banca"""

        profit_percent = (self.data['total_profit'] / self.data['bankroll_initial'] * 100)

        banca = f"""
💰 **GESTÃO DE BANCA**

💵 **Saldo Atual:** R$ {self.data['bankroll_current']:.2f}

📊 **Evolução:**
├─ Inicial: R$ {self.data['bankroll_initial']:.2f}
├─ Lucro: R$ {self.data['total_profit']:.2f}
└─ Variação: {profit_percent:+.1f}%

🎯 **Stakes Sugeridos:**
├─ Conservador (1%): R$ {self.data['bankroll_current']*0.01:.2f}
├─ Moderado (2%): R$ {self.data['bankroll_current']*0.02:.2f}
└─ Agressivo (3%): R$ {self.data['bankroll_current']*0.03:.2f}

⚠️ **Limites de Segurança:**
├─ Stop Loss Diário: R$ {self.data['bankroll_current']*0.10:.2f} (-10%)
└─ Take Profit: R$ {self.data['bankroll_current']*0.30:.2f} (+30%)
        """

        keyboard = [
            [
                InlineKeyboardButton("➕ Depositar", callback_data='banca_deposit'),
                InlineKeyboardButton("➖ Retirar", callback_data='banca_withdraw')
            ],
            [InlineKeyboardButton("🔄 Atualizar Banca", callback_data='banca_update')]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await update.message.reply_text(banca, parse_mode='Markdown', reply_markup=reply_markup)

    async def cmd_ultimosinal(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Comando /ultimosinal"""

        if not self.signals_file.exists():
            await update.message.reply_text("Nenhum sinal enviado ainda.")
            return

        with open(self.signals_file, 'r') as f:
            signals = json.load(f)

        if not signals:
            await update.message.reply_text("Nenhum sinal enviado ainda.")
            return

        last = signals[-1]

        sinal = f"""
🎯 **ÚLTIMO SINAL**

📍 **{last['prediction']}**

📊 **Detalhes:**
├─ Tipo: {last['type']}
├─ Confiança: {last['confidence']:.1f}%
├─ Horário: {datetime.fromisoformat(last['timestamp']).strftime('%H:%M:%S')}

🔍 **Análise:**
{json.dumps(last['details'], indent=2)}
        """

        keyboard = [
            [
                InlineKeyboardButton("✅ Ganhei", callback_data='feedback_win'),
                InlineKeyboardButton("❌ Perdi", callback_data='feedback_loss')
            ],
            [InlineKeyboardButton("⏭️ Pulei", callback_data='feedback_skip')]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await update.message.reply_text(sinal, parse_mode='Markdown', reply_markup=reply_markup)

    async def cmd_pausar(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Comando /pausar"""

        self.data['paused'] = True
        self.save_data()

        await update.message.reply_text(
            "⏸️ **SINAIS PAUSADOS**\n\nNenhum sinal será enviado até você usar /retomar",
            parse_mode='Markdown'
        )

    async def cmd_retomar(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Comando /retomar"""

        self.data['paused'] = False
        self.save_data()

        await update.message.reply_text(
            "▶️ **SINAIS RETOMADOS**\n\nVoltando a enviar sinais!",
            parse_mode='Markdown'
        )

    async def cmd_configurar(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Comando /configurar"""

        config = f"""
⚙️ **CONFIGURAÇÕES**

🎯 **Sinais:**
├─ Confiança Mínima: {self.data['min_confidence']}%
├─ Status: {'⏸️ Pausado' if self.data['paused'] else '▶️ Ativo'}

💰 **Banca:**
├─ Valor Inicial: R$ {self.data['bankroll_initial']:.2f}
└─ Valor Atual: R$ {self.data['bankroll_current']:.2f}

Escolha o que deseja configurar:
        """

        keyboard = [
            [InlineKeyboardButton("🎯 Alterar Confiança Mínima", callback_data='config_confidence')],
            [InlineKeyboardButton("💰 Redefinir Banca", callback_data='config_bankroll')],
            [InlineKeyboardButton("🔔 Configurar Alertas", callback_data='config_alerts')]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await update.message.reply_text(config, parse_mode='Markdown', reply_markup=reply_markup)

    async def cmd_lucro(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Comando /lucro"""

        lucro = f"""
💰 **LUCRO/PREJUÍZO**

📊 **Hoje:**
Lucro: R$ {self.data['total_profit']:+.2f}
ROI: {(self.data['total_profit']/self.data['bankroll_initial']*100):+.1f}%

📈 **Performance:**
├─ Ganhas: {self.data['wins']} apostas
├─ Perdidas: {self.data['losses']} apostas
└─ Total: {self.data['total_bets']} apostas

💵 **Evolução da Banca:**
R$ {self.data['bankroll_initial']:.2f} → R$ {self.data['bankroll_current']:.2f}

{'📈 LUCRO' if self.data['total_profit'] > 0 else '📉 PREJUÍZO' if self.data['total_profit'] < 0 else '➡️ EMPATE'}
        """

        await update.message.reply_text(lucro, parse_mode='Markdown')

    async def cmd_help(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Comando /help"""

        help_text = """
❓ **AJUDA - BETANO ANALYZER**

**📊 COMANDOS DE INFORMAÇÃO:**

/stats - Ver estatísticas completas
/banca - Gerenciar bankroll
/lucro - Ver lucro/prejuízo
/roi - Calcular ROI
/ultimosinal - Ver último sinal
/historico - Histórico de sinais

**⚙️ COMANDOS DE CONTROLE:**

/pausar - Pausar envio de sinais
/retomar - Retomar sinais
/configurar - Ajustar preferências

**🎯 COMANDOS DE ANÁLISE:**

/analise - Análise atual
/padroes - Padrões detectados
/mesa - Status da mesa

**💡 DICAS:**

1. Use /pausar quando for parar
2. Acompanhe /stats regularmente
3. Informe resultados (✅/❌) nos sinais
4. Respeite gestão de banca

**🆘 SUPORTE:**
Se tiver dúvidas, use /sobre
        """

        await update.message.reply_text(help_text, parse_mode='Markdown')

    async def button_callback(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler para botões"""

        query = update.callback_query
        await query.answer()

        if query.data == 'stats_refresh':
            # Recarregar stats
            self.data = self.load_data()
            win_rate = (self.data['wins'] / self.data['total_bets'] * 100) if self.data['total_bets'] > 0 else 0

            stats = f"""
📊 **ESTATÍSTICAS ATUALIZADAS**

💰 **BANCA**
├─ Atual: R$ {self.data['bankroll_current']:.2f}
├─ Lucro: R$ {self.data['total_profit']:.2f}

🎯 **APOSTAS**
├─ Total: {self.data['total_bets']}
├─ Ganhas: {self.data['wins']} ✅
├─ Taxa: {win_rate:.1f}%

📈 Atualizado: {datetime.now().strftime('%H:%M:%S')}
            """

            await query.edit_message_text(stats, parse_mode='Markdown')

        elif query.data == 'feedback_win':
            self.data['wins'] += 1
            self.data['total_bets'] += 1
            self.save_data()
            await query.edit_message_text("✅ **REGISTRADO!** Vitória contabilizada! 🎉")

        elif query.data == 'feedback_loss':
            self.data['losses'] += 1
            self.data['total_bets'] += 1
            self.save_data()
            await query.edit_message_text("❌ **REGISTRADO!** Próximo será melhor! 💪")

        elif query.data == 'feedback_skip':
            await query.edit_message_text("⏭️ **REGISTRADO!** Sinal ignorado.")

    async def run(self):
        """Executa o bot"""

        app = Application.builder().token(self.token).build()

        # Comandos
        app.add_handler(CommandHandler("start", self.cmd_start))
        app.add_handler(CommandHandler("stats", self.cmd_stats))
        app.add_handler(CommandHandler("banca", self.cmd_banca))
        app.add_handler(CommandHandler("ultimosinal", self.cmd_ultimosinal))
        app.add_handler(CommandHandler("pausar", self.cmd_pausar))
        app.add_handler(CommandHandler("retomar", self.cmd_retomar))
        app.add_handler(CommandHandler("configurar", self.cmd_configurar))
        app.add_handler(CommandHandler("lucro", self.cmd_lucro))
        app.add_handler(CommandHandler("help", self.cmd_help))

        # Callbacks
        app.add_handler(CallbackQueryHandler(self.button_callback))

        logger.info("🤖 Bot Telegram Interativo iniciado!")

        await app.initialize()
        await app.start()
        await app.updater.start_polling()

        # Manter rodando
        await asyncio.Event().wait()


if __name__ == "__main__":
    bot = TelegramBotInterativo()
    asyncio.run(bot.run())
