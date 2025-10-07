"""
📊 DASHBOARD WEB INTERATIVO
Interface visual profissional!
"""

from flask import Flask, render_template, jsonify
from flask_cors import CORS
import json
from pathlib import Path
from datetime import datetime

app = Flask(__name__)
CORS(app)


def load_data():
    """Carrega dados do sistema"""

    bot_data_file = Path("data/bot_data.json")
    signals_file = Path("data/signals.json")

    bot_data = {}
    signals = []

    if bot_data_file.exists():
        with open(bot_data_file, 'r') as f:
            bot_data = json.load(f)

    if signals_file.exists():
        with open(signals_file, 'r') as f:
            signals = json.load(f)

    return bot_data, signals


@app.route('/')
def index():
    """Página principal"""
    return render_template_string(DASHBOARD_HTML)


@app.route('/api/stats')
def api_stats():
    """API de estatísticas"""

    bot_data, signals = load_data()

    win_rate = 0
    if bot_data.get('total_bets', 0) > 0:
        win_rate = (bot_data.get('wins', 0) / bot_data['total_bets'] * 100)

    return jsonify({
        'bankroll_current': bot_data.get('bankroll_current', 0),
        'total_profit': bot_data.get('total_profit', 0),
        'win_rate': win_rate,
        'total_bets': bot_data.get('total_bets', 0),
        'wins': bot_data.get('wins', 0),
        'losses': bot_data.get('losses', 0),
        'signals_today': len(signals),
        'status': 'Pausado' if bot_data.get('paused', False) else 'Ativo'
    })


@app.route('/api/signals')
def api_signals():
    """API de sinais"""

    _, signals = load_data()

    # Últimos 10 sinais
    recent_signals = signals[-10:] if len(signals) > 10 else signals

    return jsonify(recent_signals)


@app.route('/api/chart/equity')
def api_chart_equity():
    """API de gráfico de equity"""

    # TODO: Implementar curva de equity real
    return jsonify({
        'labels': list(range(1, 11)),
        'data': [1000, 1020, 1015, 1040, 1030, 1055, 1050, 1070, 1085, 1100]
    })


# HTML do Dashboard
DASHBOARD_HTML = '''
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Betano Analyzer Dashboard</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #fff;
            padding: 20px;
        }

        .container {
            max-width: 1400px;
            margin: 0 auto;
        }

        header {
            text-align: center;
            padding: 30px 0;
            background: rgba(0,0,0,0.3);
            border-radius: 15px;
            margin-bottom: 30px;
        }

        h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }

        .status {
            display: inline-block;
            padding: 8px 20px;
            background: #4ade80;
            border-radius: 20px;
            font-weight: bold;
            animation: pulse 2s infinite;
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.6; }
        }

        .metrics-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }

        .metric-card {
            background: rgba(255,255,255,0.1);
            padding: 25px;
            border-radius: 15px;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255,255,255,0.2);
            transition: transform 0.3s;
        }

        .metric-card:hover {
            transform: translateY(-5px);
        }

        .metric-label {
            font-size: 0.9em;
            opacity: 0.8;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 10px;
        }

        .metric-value {
            font-size: 2.5em;
            font-weight: bold;
            margin: 10px 0;
        }

        .metric-change {
            font-size: 0.9em;
            opacity: 0.9;
        }

        .positive { color: #4ade80; }
        .negative { color: #ef4444; }

        .chart-container {
            background: rgba(255,255,255,0.1);
            padding: 25px;
            border-radius: 15px;
            backdrop-filter: blur(10px);
            margin-bottom: 30px;
        }

        .signals-container {
            background: rgba(255,255,255,0.1);
            padding: 25px;
            border-radius: 15px;
            backdrop-filter: blur(10px);
        }

        .signal-item {
            background: rgba(0,0,0,0.2);
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 10px;
            border-left: 4px solid #667eea;
        }

        .signal-header {
            display: flex;
            justify-content: space-between;
            margin-bottom: 10px;
        }

        .signal-prediction {
            font-size: 1.3em;
            font-weight: bold;
        }

        .signal-confidence {
            padding: 5px 15px;
            background: rgba(255,255,255,0.2);
            border-radius: 20px;
        }

        .refresh-btn {
            background: #4ade80;
            color: #000;
            border: none;
            padding: 12px 30px;
            border-radius: 25px;
            font-weight: bold;
            cursor: pointer;
            margin: 20px auto;
            display: block;
            transition: all 0.3s;
        }

        .refresh-btn:hover {
            background: #22c55e;
            transform: scale(1.05);
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🤖 BETANO ANALYZER DASHBOARD</h1>
            <div class="status" id="status">● SISTEMA ONLINE</div>
        </header>

        <div class="metrics-grid">
            <div class="metric-card">
                <div class="metric-label">💰 Banca Atual</div>
                <div class="metric-value" id="bankroll">R$ 0,00</div>
                <div class="metric-change" id="profit">+R$ 0,00</div>
            </div>

            <div class="metric-card">
                <div class="metric-label">📊 Taxa de Acerto</div>
                <div class="metric-value" id="winRate">0%</div>
                <div class="metric-change"><span id="wins">0</span> ganhas / <span id="losses">0</span> perdidas</div>
            </div>

            <div class="metric-card">
                <div class="metric-label">🎯 Total de Apostas</div>
                <div class="metric-value" id="totalBets">0</div>
                <div class="metric-change"><span id="signalsToday">0</span> sinais hoje</div>
            </div>

            <div class="metric-card">
                <div class="metric-label">📈 ROI</div>
                <div class="metric-value" id="roi">0%</div>
                <div class="metric-change">Retorno sobre investimento</div>
            </div>
        </div>

        <div class="chart-container">
            <h2 style="margin-bottom: 20px;">📈 Evolução da Banca</h2>
            <canvas id="equityChart"></canvas>
        </div>

        <div class="signals-container">
            <h2 style="margin-bottom: 20px;">🎯 Últimos Sinais</h2>
            <div id="signalsList"></div>
        </div>

        <button class="refresh-btn" onclick="loadData()">🔄 Atualizar Dados</button>
    </div>

    <script>
        let equityChart;

        async function loadData() {
            try {
                // Carregar stats
                const statsRes = await fetch('/api/stats');
                const stats = await statsRes.json();

                document.getElementById('bankroll').textContent = `R$ ${stats.bankroll_current.toFixed(2)}`;
                document.getElementById('profit').textContent = `${stats.total_profit >= 0 ? '+' : ''}R$ ${stats.total_profit.toFixed(2)}`;
                document.getElementById('profit').className = stats.total_profit >= 0 ? 'metric-change positive' : 'metric-change negative';

                document.getElementById('winRate').textContent = `${stats.win_rate.toFixed(1)}%`;
                document.getElementById('wins').textContent = stats.wins;
                document.getElementById('losses').textContent = stats.losses;

                document.getElementById('totalBets').textContent = stats.total_bets;
                document.getElementById('signalsToday').textContent = stats.signals_today;

                const roi = stats.total_profit > 0 ? (stats.total_profit / 1000 * 100) : 0;
                document.getElementById('roi').textContent = `${roi >= 0 ? '+' : ''}${roi.toFixed(1)}%`;
                document.getElementById('roi').className = roi >= 0 ? 'metric-value positive' : 'metric-value negative';

                document.getElementById('status').textContent = `● ${stats.status.toUpperCase()}`;

                // Carregar sinais
                const signalsRes = await fetch('/api/signals');
                const signals = await signalsRes.json();

                const signalsList = document.getElementById('signalsList');
                signalsList.innerHTML = '';

                if (signals.length === 0) {
                    signalsList.innerHTML = '<p>Nenhum sinal enviado ainda.</p>';
                } else {
                    signals.reverse().forEach(signal => {
                        const div = document.createElement('div');
                        div.className = 'signal-item';
                        div.innerHTML = `
                            <div class="signal-header">
                                <span class="signal-prediction">🎯 ${signal.prediction}</span>
                                <span class="signal-confidence">${signal.confidence.toFixed(0)}%</span>
                            </div>
                            <div>
                                <strong>Tipo:</strong> ${signal.type} |
                                <strong>Horário:</strong> ${new Date(signal.timestamp).toLocaleTimeString('pt-BR')}
                            </div>
                        `;
                        signalsList.appendChild(div);
                    });
                }

                // Atualizar gráfico
                updateChart();

            } catch (error) {
                console.error('Erro ao carregar dados:', error);
            }
        }

        async function updateChart() {
            const res = await fetch('/api/chart/equity');
            const data = await res.json();

            const ctx = document.getElementById('equityChart').getContext('2d');

            if (equityChart) {
                equityChart.destroy();
            }

            equityChart = new Chart(ctx, {
                type: 'line',
                data: {
                    labels: data.labels,
                    datasets: [{
                        label: 'Banca (R$)',
                        data: data.data,
                        borderColor: '#4ade80',
                        backgroundColor: 'rgba(74, 222, 128, 0.1)',
                        borderWidth: 3,
                        fill: true,
                        tension: 0.4
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        legend: {
                            labels: { color: '#fff' }
                        }
                    },
                    scales: {
                        y: {
                            ticks: { color: '#fff' },
                            grid: { color: 'rgba(255,255,255,0.1)' }
                        },
                        x: {
                            ticks: { color: '#fff' },
                            grid: { color: 'rgba(255,255,255,0.1)' }
                        }
                    }
                }
            });
        }

        // Carregar dados ao iniciar
        loadData();

        // Atualizar a cada 10 segundos
        setInterval(loadData, 10000);
    </script>
</body>
</html>
'''


def render_template_string(template):
    return template


if __name__ == "__main__":
    print("\n🚀 Iniciando Dashboard Web...")
    print("📊 Acesse: http://localhost:5000")
    print("⏹️  Para parar: CTRL+C\n")

    app.run(debug=True, port=5000)
