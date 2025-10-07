"""
🎯 SISTEMA DE ANÁLISE MULTI-MESA
Monitora várias mesas simultaneamente!
"""

import asyncio
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
from dataclasses import dataclass
import json

from core.scraper import BetanoScraper
from core.analyzer import PatternAnalyzer, GameResult
from core.telegram_bot import TelegramNotifier


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class TableStats:
    """Estatísticas de uma mesa"""
    table_id: str
    table_name: str
    total_rounds: int
    player_wins: int
    banker_wins: int
    ties: int
    current_streak: int
    streak_type: str
    last_pattern_confidence: float
    last_update: datetime
    is_hot: bool  # Mesa "quente" com padrões fortes


class MultiTableAnalyzer:
    """Analisa múltiplas mesas simultaneamente"""

    def __init__(self, telegram_token: str = None, chat_id: str = None):
        self.tables: Dict[str, PatternAnalyzer] = {}
        self.table_stats: Dict[str, TableStats] = {}
        self.telegram = TelegramNotifier(telegram_token, chat_id) if telegram_token else None

        # Configurações
        self.min_confidence = 65
        self.hot_table_threshold = 75  # Confiança para considerar mesa "quente"
        self.max_tables = 5

        # Dados
        self.data_dir = Path("data/multi_mesa")
        self.data_dir.mkdir(parents=True, exist_ok=True)

    def add_table(self, table_id: str, table_name: str = None):
        """Adiciona uma mesa para monitoramento"""

        if table_id in self.tables:
            logger.warning(f"Mesa {table_id} já está sendo monitorada")
            return

        if len(self.tables) >= self.max_tables:
            logger.warning(f"Limite de {self.max_tables} mesas atingido")
            return

        self.tables[table_id] = PatternAnalyzer()
        self.table_stats[table_id] = TableStats(
            table_id=table_id,
            table_name=table_name or f"Mesa {table_id}",
            total_rounds=0,
            player_wins=0,
            banker_wins=0,
            ties=0,
            current_streak=0,
            streak_type="NONE",
            last_pattern_confidence=0.0,
            last_update=datetime.now(),
            is_hot=False
        )

        logger.info(f"✅ Mesa adicionada: {table_name or table_id}")

    def remove_table(self, table_id: str):
        """Remove uma mesa do monitoramento"""

        if table_id in self.tables:
            del self.tables[table_id]
            del self.table_stats[table_id]
            logger.info(f"❌ Mesa removida: {table_id}")

    def add_result(self, table_id: str, outcome: str, round_number: int = None):
        """Adiciona resultado a uma mesa específica"""

        if table_id not in self.tables:
            logger.warning(f"Mesa {table_id} não encontrada")
            return

        # Criar GameResult
        result = GameResult(
            outcome=outcome,
            timestamp=datetime.now(),
            table_id=table_id,
            round_number=round_number or 0
        )

        # Adicionar ao analisador
        self.tables[table_id].add_result(result)

        # Atualizar estatísticas
        stats = self.table_stats[table_id]
        stats.total_rounds += 1
        stats.last_update = datetime.now()

        if outcome == 'PLAYER':
            stats.player_wins += 1
        elif outcome == 'BANKER':
            stats.banker_wins += 1
        elif outcome == 'TIE':
            stats.ties += 1

        # Atualizar streak
        history = self.tables[table_id].history
        if len(history) >= 2:
            if history[-1].outcome == history[-2].outcome:
                if stats.streak_type == history[-1].outcome:
                    stats.current_streak += 1
                else:
                    stats.current_streak = 2
                    stats.streak_type = history[-1].outcome
            else:
                stats.current_streak = 1
                stats.streak_type = history[-1].outcome

        # Verificar padrão
        pattern = self.tables[table_id].get_best_signal(min_confidence=self.min_confidence)
        if pattern:
            stats.last_pattern_confidence = pattern.confidence
            stats.is_hot = pattern.confidence >= self.hot_table_threshold
        else:
            stats.last_pattern_confidence = 0.0
            stats.is_hot = False

    def get_best_table(self) -> Optional[str]:
        """Retorna a mesa com melhor oportunidade"""

        if not self.table_stats:
            return None

        # Ordenar por confiança do último padrão
        sorted_tables = sorted(
            self.table_stats.items(),
            key=lambda x: x[1].last_pattern_confidence,
            reverse=True
        )

        best_table_id, best_stats = sorted_tables[0]

        if best_stats.last_pattern_confidence >= self.min_confidence:
            return best_table_id

        return None

    def get_hot_tables(self) -> List[str]:
        """Retorna mesas "quentes" com padrões fortes"""

        hot_tables = [
            table_id for table_id, stats in self.table_stats.items()
            if stats.is_hot
        ]

        return hot_tables

    def get_table_signal(self, table_id: str) -> Optional[dict]:
        """Obtém sinal de uma mesa específica"""

        if table_id not in self.tables:
            return None

        pattern = self.tables[table_id].get_best_signal(min_confidence=self.min_confidence)

        if not pattern:
            return None

        stats = self.table_stats[table_id]

        return {
            'table_id': table_id,
            'table_name': stats.table_name,
            'prediction': pattern.prediction,
            'confidence': pattern.confidence,
            'pattern_type': pattern.type,
            'details': pattern.details,
            'total_rounds': stats.total_rounds,
            'timestamp': datetime.now().isoformat()
        }

    async def send_best_signal(self):
        """Envia sinal da melhor mesa"""

        best_table = self.get_best_table()

        if not best_table:
            logger.info("Nenhuma mesa com sinal forte no momento")
            return

        signal = self.get_table_signal(best_table)

        if not signal:
            return

        # Formatar mensagem
        message = f"""
🎯🔥 SINAL MULTI-MESA 🔥🎯

📍 MESA: {signal['table_name']}

🎲 PREDIÇÃO: **{signal['prediction']}**

📊 CONFIANÇA: **{signal['confidence']:.1f}%**

🔍 PADRÃO: {signal['pattern_type']}

📈 RODADAS: {signal['total_rounds']}

⏰ {datetime.now().strftime('%H:%M:%S')}

💡 Esta é a melhor oportunidade entre {len(self.tables)} mesas monitoradas!
        """

        # Enviar via Telegram
        if self.telegram:
            await self.telegram.send_signal(
                prediction=signal['prediction'],
                confidence=signal['confidence'],
                pattern_type=signal['pattern_type'],
                details=signal['details'],
                custom_message=message
            )
            logger.info(f"📱 Sinal enviado: {signal['table_name']} - {signal['prediction']} ({signal['confidence']:.1f}%)")

        # Salvar sinal
        self.save_signal(signal)

    def save_signal(self, signal: dict):
        """Salva sinal em arquivo"""

        signals_file = self.data_dir / "signals_multi_mesa.json"

        signals = []
        if signals_file.exists():
            with open(signals_file, 'r') as f:
                signals = json.load(f)

        signals.append(signal)

        # Manter apenas últimos 100 sinais
        if len(signals) > 100:
            signals = signals[-100:]

        with open(signals_file, 'w') as f:
            json.dump(signals, f, indent=2)

    def get_comparison_report(self) -> str:
        """Gera relatório comparativo de todas as mesas"""

        if not self.table_stats:
            return "Nenhuma mesa sendo monitorada."

        report = "\n" + "="*60 + "\n"
        report += "📊 COMPARATIVO DE MESAS\n"
        report += "="*60 + "\n\n"

        # Ordenar por confiança
        sorted_tables = sorted(
            self.table_stats.items(),
            key=lambda x: x[1].last_pattern_confidence,
            reverse=True
        )

        for rank, (table_id, stats) in enumerate(sorted_tables, 1):
            status = "🔥 QUENTE" if stats.is_hot else "⚪ NORMAL"

            report += f"{rank}. {stats.table_name} {status}\n"
            report += f"   ├─ Rodadas: {stats.total_rounds}\n"
            report += f"   ├─ Player: {stats.player_wins} | Banker: {stats.banker_wins} | Tie: {stats.ties}\n"
            report += f"   ├─ Streak: {stats.current_streak}x {stats.streak_type}\n"
            report += f"   ├─ Última confiança: {stats.last_pattern_confidence:.1f}%\n"

            # Obter sinal atual
            pattern = self.tables[table_id].get_best_signal(min_confidence=self.min_confidence)
            if pattern:
                report += f"   └─ 🎯 SINAL: {pattern.prediction} ({pattern.confidence:.1f}%)\n"
            else:
                report += f"   └─ Aguardando padrão...\n"

            report += "\n"

        # Estatísticas gerais
        total_rounds = sum(s.total_rounds for s in self.table_stats.values())
        hot_count = len(self.get_hot_tables())

        report += "="*60 + "\n"
        report += f"📊 RESUMO:\n"
        report += f"   Mesas monitoradas: {len(self.tables)}\n"
        report += f"   Mesas quentes: {hot_count}\n"
        report += f"   Total de rodadas: {total_rounds}\n"
        report += "="*60 + "\n"

        return report

    def save_state(self):
        """Salva estado atual de todas as mesas"""

        state = {
            'timestamp': datetime.now().isoformat(),
            'tables': {}
        }

        for table_id, stats in self.table_stats.items():
            state['tables'][table_id] = {
                'table_name': stats.table_name,
                'total_rounds': stats.total_rounds,
                'player_wins': stats.player_wins,
                'banker_wins': stats.banker_wins,
                'ties': stats.ties,
                'current_streak': stats.current_streak,
                'streak_type': stats.streak_type,
                'last_pattern_confidence': stats.last_pattern_confidence,
                'is_hot': stats.is_hot
            }

        state_file = self.data_dir / "multi_mesa_state.json"
        with open(state_file, 'w') as f:
            json.dump(state, f, indent=2)


async def demo_multi_mesa():
    """Demonstração do sistema multi-mesa"""

    print("\n🎯 DEMO: ANÁLISE MULTI-MESA\n")

    # Criar analisador
    analyzer = MultiTableAnalyzer()

    # Adicionar mesas
    analyzer.add_table("MESA_01", "Bacarat Classic")
    analyzer.add_table("MESA_02", "Bacarat Lightning")
    analyzer.add_table("MESA_03", "Speed Bacarat")

    print("✅ 3 mesas adicionadas para monitoramento\n")

    # Simular resultados
    import random

    print("📊 Simulando 20 rodadas em cada mesa...\n")

    for round_num in range(1, 21):
        for table_id in ["MESA_01", "MESA_02", "MESA_03"]:
            # Simular resultado
            outcome = random.choice(['PLAYER', 'BANKER', 'TIE'])
            analyzer.add_result(table_id, outcome, round_num)

        await asyncio.sleep(0.1)  # Simular tempo entre rodadas

    # Mostrar relatório
    print(analyzer.get_comparison_report())

    # Verificar melhor mesa
    best_table = analyzer.get_best_table()
    if best_table:
        print(f"\n🏆 MELHOR MESA: {analyzer.table_stats[best_table].table_name}")

        signal = analyzer.get_table_signal(best_table)
        if signal:
            print(f"🎯 SINAL: {signal['prediction']} ({signal['confidence']:.1f}%)")

    # Mesas quentes
    hot_tables = analyzer.get_hot_tables()
    if hot_tables:
        print(f"\n🔥 MESAS QUENTES ({len(hot_tables)}):")
        for table_id in hot_tables:
            print(f"   - {analyzer.table_stats[table_id].table_name}")

    # Salvar estado
    analyzer.save_state()
    print("\n💾 Estado salvo em: data/multi_mesa/multi_mesa_state.json")


if __name__ == "__main__":
    asyncio.run(demo_multi_mesa())
