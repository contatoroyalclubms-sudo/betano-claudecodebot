"""
📊 SISTEMA DE BACKTESTING
Teste estratégias com dados históricos!
"""

import json
import pandas as pd
from datetime import datetime
from pathlib import Path
from core.analyzer import PatternAnalyzer, GameResult
import matplotlib.pyplot as plt


class Backtester:
    """Sistema de backtesting completo"""

    def __init__(self, initial_bankroll=1000.0):
        self.initial_bankroll = initial_bankroll
        self.bankroll = initial_bankroll
        self.analyzer = PatternAnalyzer()

        # Resultados
        self.trades = []
        self.equity_curve = [initial_bankroll]

    def load_historical_data(self, file_path):
        """Carrega dados históricos"""

        with open(file_path, 'r') as f:
            data = json.load(f)

        results = []
        for item in data:
            results.append(GameResult(
                outcome=item['outcome'],
                timestamp=datetime.fromisoformat(item['timestamp']),
                table_id=item.get('table_id', 'HISTORICAL'),
                round_number=item.get('round_number', 0)
            ))

        return results

    def run_backtest(self, historical_results, min_confidence=65, stake_percent=0.02):
        """Executa backtest"""

        print("\n" + "="*60)
        print("📊 INICIANDO BACKTESTING")
        print("="*60)
        print(f"   Dados: {len(historical_results)} rodadas")
        print(f"   Banca inicial: R$ {self.initial_bankroll:.2f}")
        print(f"   Confiança mínima: {min_confidence}%")
        print(f"   Stake: {stake_percent*100}% da banca")
        print("="*60 + "\n")

        wins = 0
        losses = 0
        signals = 0

        for i, result in enumerate(historical_results, 1):
            # Adicionar ao analisador
            self.analyzer.add_result(result)

            # Buscar sinal
            pattern = self.analyzer.get_best_signal(min_confidence=min_confidence)

            if pattern:
                signals += 1

                # Calcular stake
                stake = self.bankroll * stake_percent

                # Simular aposta
                prediction_correct = (
                    (pattern.prediction == 'PLAYER' and result.outcome == 'PLAYER') or
                    (pattern.prediction == 'BANKER' and result.outcome == 'BANKER')
                )

                if prediction_correct:
                    # Ganhou (odds ~1.95)
                    profit = stake * 0.95
                    self.bankroll += profit
                    wins += 1
                    outcome = '✅ WIN'
                else:
                    # Perdeu
                    self.bankroll -= stake
                    losses += 1
                    outcome = '❌ LOSS'

                # Registrar trade
                trade = {
                    'round': i,
                    'pattern': pattern.type,
                    'prediction': pattern.prediction,
                    'actual': result.outcome,
                    'confidence': pattern.confidence,
                    'stake': stake,
                    'profit': profit if prediction_correct else -stake,
                    'bankroll': self.bankroll,
                    'outcome': outcome
                }

                self.trades.append(trade)
                self.equity_curve.append(self.bankroll)

                print(f"[{i:04d}] {outcome} | {pattern.type} → {pattern.prediction} "
                      f"({pattern.confidence:.0f}%) | Banca: R$ {self.bankroll:.2f}")

        # Resultados finais
        self.print_results(signals, wins, losses)
        self.save_results()

        return self.get_metrics()

    def print_results(self, signals, wins, losses):
        """Imprime resultados"""

        profit = self.bankroll - self.initial_bankroll
        roi = (profit / self.initial_bankroll) * 100
        win_rate = (wins / signals * 100) if signals > 0 else 0

        print("\n" + "="*60)
        print("📈 RESULTADOS DO BACKTESTING")
        print("="*60)
        print(f"\n💰 FINANCEIRO:")
        print(f"   Banca Inicial: R$ {self.initial_bankroll:.2f}")
        print(f"   Banca Final: R$ {self.bankroll:.2f}")
        print(f"   Lucro/Prejuízo: R$ {profit:+.2f}")
        print(f"   ROI: {roi:+.2f}%")

        print(f"\n🎯 OPERAÇÕES:")
        print(f"   Sinais Gerados: {signals}")
        print(f"   Ganhas: {wins} ✅")
        print(f"   Perdidas: {losses} ❌")
        print(f"   Taxa de Acerto: {win_rate:.1f}%")

        if signals > 0:
            avg_profit = profit / signals
            print(f"\n📊 MÉDIAS:")
            print(f"   Lucro Médio por Trade: R$ {avg_profit:+.2f}")

        print("\n" + "="*60)

    def get_metrics(self):
        """Retorna métricas"""

        if not self.trades:
            return {}

        df = pd.DataFrame(self.trades)

        profit = self.bankroll - self.initial_bankroll
        roi = (profit / self.initial_bankroll) * 100

        wins = len(df[df['profit'] > 0])
        losses = len(df[df['profit'] < 0])
        win_rate = (wins / len(df) * 100) if len(df) > 0 else 0

        # Drawdown
        peak = self.initial_bankroll
        max_dd = 0
        for equity in self.equity_curve:
            if equity > peak:
                peak = equity
            dd = (peak - equity) / peak * 100
            if dd > max_dd:
                max_dd = dd

        return {
            'total_trades': len(df),
            'wins': wins,
            'losses': losses,
            'win_rate': win_rate,
            'profit': profit,
            'roi': roi,
            'max_drawdown': max_dd,
            'final_bankroll': self.bankroll
        }

    def save_results(self):
        """Salva resultados"""

        results = {
            'timestamp': datetime.now().isoformat(),
            'initial_bankroll': self.initial_bankroll,
            'final_bankroll': self.bankroll,
            'trades': self.trades,
            'metrics': self.get_metrics()
        }

        output_file = Path(f"data/backtest_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")

        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2)

        print(f"\n💾 Resultados salvos em: {output_file}")

    def plot_equity_curve(self):
        """Plota curva de equity"""

        plt.figure(figsize=(12, 6))
        plt.plot(self.equity_curve, linewidth=2)
        plt.axhline(y=self.initial_bankroll, color='r', linestyle='--', label='Banca Inicial')
        plt.title('Curva de Equity - Backtesting', fontsize=14, fontweight='bold')
        plt.xlabel('Trades')
        plt.ylabel('Bankroll (R$)')
        plt.grid(True, alpha=0.3)
        plt.legend()

        output_file = f"data/equity_curve_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        print(f"📈 Gráfico salvo em: {output_file}")

        plt.show()


def create_sample_data():
    """Cria dados de exemplo para teste"""

    import random

    results = []

    # Simular 500 rodadas
    for i in range(500):
        outcome = random.choice(['PLAYER', 'BANKER', 'TIE'])

        results.append({
            'outcome': outcome,
            'timestamp': datetime.now().isoformat(),
            'table_id': 'SAMPLE',
            'round_number': i + 1
        })

    with open('data/sample_historical.json', 'w') as f:
        json.dump(results, f, indent=2)

    print("✅ Dados de exemplo criados: data/sample_historical.json")


if __name__ == "__main__":
    print("\n🎯 BACKTESTING SYSTEM\n")

    # Criar dados de exemplo se não existir
    if not Path('data/sample_historical.json').exists():
        print("Criando dados de exemplo...")
        create_sample_data()

    # Executar backtest
    backtester = Backtester(initial_bankroll=1000.0)

    # Carregar dados históricos
    results = backtester.load_historical_data('data/sample_historical.json')

    # Rodar backtest
    metrics = backtester.run_backtest(
        results,
        min_confidence=65,
        stake_percent=0.02  # 2% da banca
    )

    # Plotar gráfico
    try:
        backtester.plot_equity_curve()
    except:
        print("⚠️ Matplotlib não disponível - pulando gráfico")
