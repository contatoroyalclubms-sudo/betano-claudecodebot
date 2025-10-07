"""
🎯 SISTEMA DE CONFLUÊNCIA 100%
Só sinaliza quando TODOS os 5 gráficos concordam
"""

import logging
from typing import Dict, List, Optional
from dataclasses import dataclass
from datetime import datetime
import json

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class ConfluenceSignal:
    """Sinal com confluência completa"""
    has_confluence: bool
    signal: Optional[str]  # 'BANKER' ou 'PLAYER'
    confidence: float
    strength: str
    timestamp: datetime
    details: Dict
    action: str  # 'APOSTAR' ou 'AGUARDAR'
    reason: str


class ConfluenceAnalyzer:
    """
    ANALISADOR DE CONFLUÊNCIA 100%
    Verifica se TODOS os indicadores convergem
    """

    def __init__(self):
        # Configurações de precisão máxima
        self.required_roads = 6  # TODOS os 6 gráficos (incluindo Big Road)
        self.min_confidence_per_road = 0.65  # 65% mínimo por gráfico
        self.min_overall_confidence = 0.70  # 70% confiança geral
        self.require_unanimous = True  # TODOS devem concordar

        # Importar Big Road Analyzer
        try:
            from big_road_analyzer import BigRoadAnalyzer
            self.big_road_analyzer = BigRoadAnalyzer()
        except:
            self.big_road_analyzer = None
            logger.warning("Big Road Analyzer não disponível")

    def analyze_confluence(self, roads_analysis: Dict) -> ConfluenceSignal:
        """
        ANALISA CONFLUÊNCIA TOTAL
        Retorna sinal apenas se TUDO convergir
        """

        logger.info("🔍 Analisando confluência entre os 6 gráficos (incluindo Big Road)...")

        # Extrair predições de cada road
        predictions = {
            'main_road': self._get_main_road_prediction(roads_analysis.get('main_road', {})),
            'big_road': self._get_big_road_prediction(roads_analysis),  # NOVA ANÁLISE BIG ROAD
            'bead_plate': self._get_bead_plate_prediction(roads_analysis.get('bead_plate', {})),
            'big_eye': self._get_derived_prediction(roads_analysis.get('big_eye', {}), 'main_road', roads_analysis),
            'small_road': self._get_derived_prediction(roads_analysis.get('small_road', {}), 'main_road', roads_analysis),
            'cockroach': self._get_derived_prediction(roads_analysis.get('cockroach', {}), 'main_road', roads_analysis)
        }

        # Verificar confluência
        confluence_result = self._check_unanimous_confluence(predictions)

        if confluence_result['has_confluence']:
            return ConfluenceSignal(
                has_confluence=True,
                signal=confluence_result['signal'],
                confidence=confluence_result['confidence'],
                strength='MÁXIMA',
                timestamp=datetime.now(),
                details=predictions,
                action='APOSTAR',
                reason='Confluência 100% detectada!'
            )
        else:
            return ConfluenceSignal(
                has_confluence=False,
                signal=None,
                confidence=0.0,
                strength='INSUFICIENTE',
                timestamp=datetime.now(),
                details=predictions,
                action='AGUARDAR',
                reason=confluence_result['reason']
            )

    def _get_big_road_prediction(self, roads_analysis: Dict) -> Dict:
        """
        ANÁLISE AVANÇADA DO BIG ROAD COM CONFLUÊNCIA INTERNA
        Analisa 5 indicadores internos do Big Road
        """

        if not self.big_road_analyzer:
            return {
                'prediction': None,
                'confidence': 0.0,
                'source': 'BIG_ROAD',
                'reason': 'Big Road Analyzer não disponível'
            }

        # Obter sequência
        main_road_data = roads_analysis.get('main_road', {})
        sequence = main_road_data.get('sequence', [])

        if len(sequence) < 10:
            return {
                'prediction': None,
                'confidence': 0.0,
                'source': 'BIG_ROAD',
                'reason': f'Dados insuficientes ({len(sequence)} rodadas)'
            }

        # Análise completa do Big Road
        big_road_analysis = self.big_road_analyzer.analyze_big_road(sequence)

        # Retornar confluência do Big Road
        if big_road_analysis.confluence_prediction:
            return {
                'prediction': big_road_analysis.confluence_prediction,
                'confidence': big_road_analysis.confluence_confidence,
                'source': 'BIG_ROAD',
                'reason': f"Big Road {big_road_analysis.confluence_details.get('level', 'CONFLUÊNCIA')} - {big_road_analysis.confluence_details.get('votes', '')}",
                'details': big_road_analysis.confluence_details
            }

        return {
            'prediction': None,
            'confidence': 0.0,
            'source': 'BIG_ROAD',
            'reason': 'Big Road sem confluência interna'
        }

    def _get_main_road_prediction(self, main_road_data: Dict) -> Dict:
        """
        Extrai predição da Main Road
        """

        if not main_road_data or 'patterns' not in main_road_data:
            return {
                'prediction': None,
                'confidence': 0.0,
                'source': 'MAIN_ROAD',
                'reason': 'Dados insuficientes'
            }

        patterns = main_road_data['patterns']

        # Priorizar padrões por força
        if patterns.get('dragon', {}).get('detected'):
            dragon = patterns['dragon']
            return {
                'prediction': dragon['prediction'],
                'confidence': dragon['confidence'],
                'source': 'MAIN_ROAD',
                'reason': f"Dragon detectado ({dragon.get('length', '?')} sequência)"
            }

        if patterns.get('streak_reversal', {}).get('detected'):
            streak = patterns['streak_reversal']
            return {
                'prediction': streak['prediction'],
                'confidence': streak['confidence'],
                'source': 'MAIN_ROAD',
                'reason': f"Streak reversal ({streak.get('length', '?')} sequência)"
            }

        if patterns.get('zigzag', {}).get('detected'):
            zigzag = patterns['zigzag']
            return {
                'prediction': zigzag['prediction'],
                'confidence': zigzag['confidence'],
                'source': 'MAIN_ROAD',
                'reason': f"Zigzag detectado ({zigzag.get('length', '?')} alternâncias)"
            }

        if patterns.get('double', {}).get('detected'):
            double = patterns['double']
            return {
                'prediction': double['prediction'],
                'confidence': double['confidence'],
                'source': 'MAIN_ROAD',
                'reason': "Double pattern detectado"
            }

        return {
            'prediction': None,
            'confidence': 0.0,
            'source': 'MAIN_ROAD',
            'reason': 'Nenhum padrão forte detectado'
        }

    def _get_bead_plate_prediction(self, bead_plate_data: Dict) -> Dict:
        """
        Extrai predição do Bead Plate
        """

        if not bead_plate_data or 'patterns' not in bead_plate_data:
            return {
                'prediction': None,
                'confidence': 0.0,
                'source': 'BEAD_PLATE',
                'reason': 'Dados insuficientes'
            }

        patterns = bead_plate_data['patterns']

        if patterns.get('tendency'):
            tendency = patterns['tendency']
            return {
                'prediction': tendency['direction'],
                'confidence': tendency['confidence'],
                'source': 'BEAD_PLATE',
                'reason': f"Tendência detectada ({tendency['strength']:.1%})"
            }

        return {
            'prediction': None,
            'confidence': 0.0,
            'source': 'BEAD_PLATE',
            'reason': 'Sem tendência clara'
        }

    def _get_derived_prediction(self, derived_data: Dict, main_road_key: str, full_analysis: Dict) -> Dict:
        """
        Extrai predição de Derived Road (Big Eye, Small, Cockroach)
        """

        if not derived_data:
            return {
                'prediction': None,
                'confidence': 0.0,
                'source': derived_data.get('type', 'DERIVED'),
                'reason': 'Dados insuficientes'
            }

        road_type = derived_data.get('type', 'DERIVED')
        derived_prediction = derived_data.get('prediction')
        confidence = derived_data.get('confidence', 0.0)

        # Derived roads indicam se padrão continua ou quebra
        # Precisamos da Main Road para interpretar

        main_road_data = full_analysis.get(main_road_key, {})
        last_results = main_road_data.get('last_10', [])

        if not last_results:
            return {
                'prediction': None,
                'confidence': 0.0,
                'source': road_type,
                'reason': 'Main road sem dados'
            }

        last_result = last_results[-1] if last_results else None

        if derived_prediction == 'PATTERN_CONTINUES':
            # Padrão continua = aposta no mesmo
            return {
                'prediction': last_result,
                'confidence': confidence,
                'source': road_type,
                'reason': 'Padrão deve continuar'
            }
        elif derived_prediction == 'PATTERN_BREAKS':
            # Padrão quebra = aposta no oposto
            opposite = 'PLAYER' if last_result == 'BANKER' else 'BANKER'
            return {
                'prediction': opposite,
                'confidence': confidence,
                'source': road_type,
                'reason': 'Padrão deve quebrar'
            }
        else:
            return {
                'prediction': None,
                'confidence': 0.0,
                'source': road_type,
                'reason': 'Sinal neutro'
            }

    def _check_unanimous_confluence(self, predictions: Dict) -> Dict:
        """
        VERIFICA CONFLUÊNCIA UNÂNIME
        TODOS os 5 gráficos devem concordar
        """

        # Extrair predições válidas
        valid_predictions = {
            k: v for k, v in predictions.items()
            if v['prediction'] is not None and v['confidence'] >= self.min_confidence_per_road
        }

        if len(valid_predictions) < self.required_roads:
            missing = self.required_roads - len(valid_predictions)
            return {
                'has_confluence': False,
                'reason': f"Faltam {missing} gráfico(s) com sinal válido"
            }

        # Verificar se TODOS apontam mesma direção
        signals = [v['prediction'] for v in valid_predictions.values()]
        confidences = [v['confidence'] for v in valid_predictions.values()]

        # Contar votos
        banker_votes = signals.count('BANKER')
        player_votes = signals.count('PLAYER')

        total_votes = len(signals)

        # Verificar unanimidade
        if banker_votes == total_votes:
            # 100% BANKER
            return {
                'has_confluence': True,
                'signal': 'BANKER',
                'confidence': min(confidences),  # Usar menor confiança
                'votes': f"{banker_votes}/{total_votes} BANKER"
            }
        elif player_votes == total_votes:
            # 100% PLAYER
            return {
                'has_confluence': True,
                'signal': 'PLAYER',
                'confidence': min(confidences),
                'votes': f"{player_votes}/{total_votes} PLAYER"
            }
        else:
            # Divergência
            return {
                'has_confluence': False,
                'reason': f"Divergência: {banker_votes} BANKER vs {player_votes} PLAYER de {total_votes} votos"
            }

    def format_confluence_report(self, signal: ConfluenceSignal) -> str:
        """
        Formata relatório de confluência
        """

        if signal.has_confluence:
            report = f"""
╔════════════════════════════════════════╗
║  🎯 CONFLUÊNCIA 100% DETECTADA!        ║
╠════════════════════════════════════════╣
║  SINAL: {signal.signal:^30} ║
║  Confiança: {signal.confidence*100:>5.1f}%                  ║
║  Força: {signal.strength:^30} ║
║  Horário: {signal.timestamp.strftime('%H:%M:%S'):^28} ║
╠════════════════════════════════════════╣
║  ANÁLISE DOS 6 GRÁFICOS:               ║
╠════════════════════════════════════════╣
"""
            for road, data in signal.details.items():
                status = "✅" if data['prediction'] == signal.signal else "❌"
                conf = data.get('confidence', 0) * 100
                report += f"║  {status} {road.upper():15} → {data['prediction'] or 'N/A':8} ({conf:>3.0f}%) ║\n"

            report += f"""╠════════════════════════════════════════╣
║  AÇÃO: {signal.action:^31} ║
╚════════════════════════════════════════╝
"""
        else:
            report = f"""
╔════════════════════════════════════════╗
║  ⏳ AGUARDANDO CONFLUÊNCIA...          ║
╠════════════════════════════════════════╣
║  Status: {signal.strength:^29} ║
║  Motivo: {signal.reason[:29]:29} ║
╠════════════════════════════════════════╣
║  SITUAÇÃO DOS 6 GRÁFICOS:              ║
╠════════════════════════════════════════╣
"""
            for road, data in signal.details.items():
                pred = data['prediction'] or 'AGUARDANDO'
                conf = data.get('confidence', 0) * 100
                status = "✅" if data.get('confidence', 0) >= self.min_confidence_per_road else "⏳"
                report += f"║  {status} {road.upper():15} → {pred:8} ({conf:>3.0f}%) ║\n"

            report += f"""╠════════════════════════════════════════╣
║  AÇÃO: {signal.action:^31} ║
╚════════════════════════════════════════╝
"""

        return report


class ConfluenceTracker:
    """
    Rastreador de confluências ao longo do tempo
    """

    def __init__(self):
        self.confluence_history = []
        self.signals_sent = 0
        self.signals_correct = 0

    def add_confluence_check(self, signal: ConfluenceSignal):
        """Adiciona verificação de confluência ao histórico"""

        self.confluence_history.append({
            'timestamp': signal.timestamp.isoformat(),
            'has_confluence': signal.has_confluence,
            'signal': signal.signal,
            'confidence': signal.confidence,
            'details': signal.details
        })

        if signal.has_confluence:
            self.signals_sent += 1

    def register_result(self, actual_result: str):
        """Registra resultado real da rodada"""

        if not self.confluence_history:
            return

        last_signal = self.confluence_history[-1]

        if last_signal['has_confluence']:
            if last_signal['signal'] == actual_result:
                self.signals_correct += 1
                logger.info(f"✅ Sinal correto! ({self.signals_correct}/{self.signals_sent})")
            else:
                logger.info(f"❌ Sinal incorreto. ({self.signals_correct}/{self.signals_sent})")

    def get_accuracy(self) -> float:
        """Retorna taxa de acerto dos sinais com confluência"""

        if self.signals_sent == 0:
            return 0.0

        return self.signals_correct / self.signals_sent

    def get_statistics(self) -> Dict:
        """Retorna estatísticas do tracker"""

        return {
            'total_checks': len(self.confluence_history),
            'signals_with_confluence': self.signals_sent,
            'signals_correct': self.signals_correct,
            'accuracy': self.get_accuracy(),
            'confluence_rate': self.signals_sent / len(self.confluence_history) if self.confluence_history else 0
        }


# Teste
if __name__ == "__main__":
    # Simular análise de roads
    test_roads = {
        'main_road': {
            'patterns': {
                'dragon': {
                    'detected': True,
                    'prediction': 'PLAYER',
                    'confidence': 0.85
                }
            },
            'last_10': ['BANKER'] * 7
        },
        'bead_plate': {
            'patterns': {
                'tendency': {
                    'direction': 'PLAYER',
                    'confidence': 0.70,
                    'strength': 0.75
                }
            }
        },
        'big_eye': {
            'type': 'BIG_EYE',
            'prediction': 'PATTERN_BREAKS',
            'confidence': 0.72
        },
        'small_road': {
            'type': 'SMALL',
            'prediction': 'PATTERN_BREAKS',
            'confidence': 0.68
        },
        'cockroach': {
            'type': 'COCKROACH',
            'prediction': 'PATTERN_BREAKS',
            'confidence': 0.75
        }
    }

    # Testar confluência
    analyzer = ConfluenceAnalyzer()
    signal = analyzer.analyze_confluence(test_roads)

    print(analyzer.format_confluence_report(signal))
