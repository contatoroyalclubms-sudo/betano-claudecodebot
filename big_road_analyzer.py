"""
🎯 ANALISADOR ESPECÍFICO DO BIG ROAD (ESTRADA PRINCIPAL)
Análise profunda com confluência de múltiplos indicadores
"""

import logging
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from collections import deque
import numpy as np

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class BigRoadAnalysis:
    """Resultado completo da análise Big Road"""
    sequence: List[str]

    # Análises individuais
    vertical_analysis: Dict
    horizontal_analysis: Dict
    column_analysis: Dict
    pattern_analysis: Dict
    statistical_analysis: Dict

    # Confluência
    confluence_prediction: Optional[str]
    confluence_confidence: float
    confluence_details: Dict


class BigRoadAnalyzer:
    """
    ANALISADOR AVANÇADO DO BIG ROAD
    Com confluência de múltiplos indicadores internos
    """

    def __init__(self):
        self.min_data_points = 10

        # Pesos para confluência
        self.weights = {
            'vertical_pattern': 0.25,      # Padrão vertical (colunas)
            'horizontal_pattern': 0.20,    # Padrão horizontal (linhas)
            'column_tendency': 0.20,       # Tendência de colunas
            'statistical': 0.20,           # Análise estatística
            'pattern_strength': 0.15       # Força do padrão geral
        }

    def analyze_big_road(self, sequence: List[str]) -> BigRoadAnalysis:
        """
        ANÁLISE COMPLETA DO BIG ROAD
        Com confluência de 5 indicadores internos
        """

        if len(sequence) < self.min_data_points:
            logger.warning(f"Dados insuficientes: {len(sequence)}/{self.min_data_points}")
            return self._empty_analysis()

        logger.info(f"📊 Analisando Big Road com {len(sequence)} resultados...")

        # 1. ANÁLISE VERTICAL (Colunas)
        vertical = self.analyze_vertical_patterns(sequence)

        # 2. ANÁLISE HORIZONTAL (Linhas)
        horizontal = self.analyze_horizontal_patterns(sequence)

        # 3. ANÁLISE DE COLUNAS
        column = self.analyze_column_tendency(sequence)

        # 4. ANÁLISE DE PADRÕES GERAIS
        patterns = self.analyze_general_patterns(sequence)

        # 5. ANÁLISE ESTATÍSTICA
        stats = self.analyze_statistics(sequence)

        # VERIFICAR CONFLUÊNCIA
        confluence = self.check_big_road_confluence({
            'vertical': vertical,
            'horizontal': horizontal,
            'column': column,
            'patterns': patterns,
            'statistics': stats
        })

        return BigRoadAnalysis(
            sequence=sequence,
            vertical_analysis=vertical,
            horizontal_analysis=horizontal,
            column_analysis=column,
            pattern_analysis=patterns,
            statistical_analysis=stats,
            confluence_prediction=confluence['prediction'],
            confluence_confidence=confluence['confidence'],
            confluence_details=confluence  # DICIONÁRIO COMPLETO (inclui level, votes, details)
        )

    def analyze_vertical_patterns(self, sequence: List[str]) -> Dict:
        """
        ANÁLISE VERTICAL (COLUNAS)
        No Big Road, resultados iguais formam colunas verticais
        """

        logger.info("🔍 Analisando padrões verticais...")

        # Simular estrutura de colunas
        columns = self._build_columns(sequence)

        if not columns:
            return {'prediction': None, 'confidence': 0.0, 'reason': 'Sem colunas'}

        # Analisar altura das colunas
        column_heights = [len(col) for col in columns]
        avg_height = np.mean(column_heights)
        last_column_height = len(columns[-1]) if columns else 0

        # Analisar tipo da última coluna
        last_column_type = columns[-1][0] if columns and columns[-1] else None

        # REGRA: Se coluna atual é muito alta (>4), tende a quebrar
        if last_column_height >= 4:
            opposite = 'PLAYER' if last_column_type == 'BANKER' else 'BANKER'
            confidence = 0.65 + (last_column_height - 4) * 0.05
            confidence = min(confidence, 0.85)

            return {
                'prediction': opposite,
                'confidence': confidence,
                'reason': f'Coluna alta ({last_column_height}) deve quebrar',
                'column_height': last_column_height,
                'avg_height': avg_height
            }

        # REGRA: Se coluna é baixa (1-2), tende a continuar
        elif last_column_height <= 2:
            return {
                'prediction': last_column_type,
                'confidence': 0.60,
                'reason': f'Coluna baixa ({last_column_height}) deve crescer',
                'column_height': last_column_height,
                'avg_height': avg_height
            }

        return {
            'prediction': None,
            'confidence': 0.50,
            'reason': 'Coluna média - neutro',
            'column_height': last_column_height,
            'avg_height': avg_height
        }

    def analyze_horizontal_patterns(self, sequence: List[str]) -> Dict:
        """
        ANÁLISE HORIZONTAL (LINHAS)
        Padrões de alternância e sequências
        """

        logger.info("🔍 Analisando padrões horizontais...")

        if len(sequence) < 5:
            return {'prediction': None, 'confidence': 0.0}

        last_5 = sequence[-5:]

        # Detectar alternância (zigzag)
        alternations = sum(1 for i in range(len(last_5)-1) if last_5[i] != last_5[i+1])

        if alternations >= 4:
            # Zigzag forte - continua alternando
            last = sequence[-1]
            next_pred = 'PLAYER' if last == 'BANKER' else 'BANKER'

            return {
                'prediction': next_pred,
                'confidence': 0.70,
                'reason': f'Zigzag horizontal ({alternations} alternâncias)',
                'alternations': alternations
            }

        # Detectar sequência horizontal
        elif alternations == 0:
            # Todos iguais - sequência forte
            opposite = 'PLAYER' if last_5[0] == 'BANKER' else 'BANKER'

            return {
                'prediction': opposite,
                'confidence': 0.68,
                'reason': 'Sequência horizontal longa - provável quebra',
                'alternations': alternations
            }

        return {
            'prediction': None,
            'confidence': 0.50,
            'reason': 'Padrão horizontal misto',
            'alternations': alternations
        }

    def analyze_column_tendency(self, sequence: List[str]) -> Dict:
        """
        ANÁLISE DE TENDÊNCIA DAS COLUNAS
        Verifica se colunas tendem a ser altas ou baixas
        """

        logger.info("🔍 Analisando tendência de colunas...")

        columns = self._build_columns(sequence)

        if len(columns) < 3:
            return {'prediction': None, 'confidence': 0.0}

        # Analisar últimas 5 colunas
        recent_columns = columns[-5:] if len(columns) >= 5 else columns

        heights = [len(col) for col in recent_columns]
        avg_height = np.mean(heights)

        # Verificar se está formando colunas altas (>3)
        high_columns = sum(1 for h in heights if h >= 3)

        if high_columns >= 3:
            # Tendência a colunas altas - próxima também tende a ser alta
            last_type = columns[-1][0] if columns[-1] else None

            return {
                'prediction': last_type,  # Continua na mesma coluna
                'confidence': 0.65,
                'reason': f'Tendência a colunas altas (média {avg_height:.1f})',
                'avg_height': avg_height,
                'high_columns': high_columns
            }

        # Tendência a colunas baixas (1-2)
        low_columns = sum(1 for h in heights if h <= 2)

        if low_columns >= 3:
            # Tendência a trocar rápido
            last = sequence[-1]
            opposite = 'PLAYER' if last == 'BANKER' else 'BANKER'

            return {
                'prediction': opposite,
                'confidence': 0.65,
                'reason': f'Tendência a colunas baixas - troca rápida',
                'avg_height': avg_height,
                'low_columns': low_columns
            }

        return {
            'prediction': None,
            'confidence': 0.50,
            'reason': 'Tendência mista de colunas',
            'avg_height': avg_height
        }

    def analyze_general_patterns(self, sequence: List[str]) -> Dict:
        """
        ANÁLISE DE PADRÕES GERAIS DO BIG ROAD
        """

        logger.info("🔍 Analisando padrões gerais...")

        if len(sequence) < 10:
            return {'prediction': None, 'confidence': 0.0}

        # Detectar Dragon (7+)
        current_streak = 1
        last_result = sequence[-1]

        for i in range(len(sequence) - 2, -1, -1):
            if sequence[i] == last_result:
                current_streak += 1
            else:
                break

        if current_streak >= 7:
            opposite = 'PLAYER' if last_result == 'BANKER' else 'BANKER'
            return {
                'prediction': opposite,
                'confidence': 0.80,
                'reason': f'Dragon detectado ({current_streak}x)',
                'streak': current_streak
            }

        # Detectar Double (padrão BB-PP-BB)
        if len(sequence) >= 6:
            last_6 = sequence[-6:]
            if (last_6[0] == last_6[1] and
                last_6[2] == last_6[3] and
                last_6[0] != last_6[2]):

                return {
                    'prediction': last_6[0],  # Repete primeiro double
                    'confidence': 0.68,
                    'reason': 'Double pattern detectado',
                    'pattern': f"{last_6[0]}2-{last_6[2]}2"
                }

        return {
            'prediction': None,
            'confidence': 0.50,
            'reason': 'Sem padrão geral forte'
        }

    def analyze_statistics(self, sequence: List[str]) -> Dict:
        """
        ANÁLISE ESTATÍSTICA DO BIG ROAD
        """

        logger.info("🔍 Analisando estatísticas...")

        banker_count = sequence.count('BANKER')
        player_count = sequence.count('PLAYER')
        total = len(sequence)

        banker_pct = banker_count / total
        player_pct = player_count / total

        # Detectar desbalanceamento extremo
        if banker_pct >= 0.65:
            return {
                'prediction': 'PLAYER',
                'confidence': 0.62,
                'reason': f'Banker domina {banker_pct:.0%} - rebalancear',
                'banker_pct': banker_pct,
                'player_pct': player_pct
            }
        elif player_pct >= 0.65:
            return {
                'prediction': 'BANKER',
                'confidence': 0.62,
                'reason': f'Player domina {player_pct:.0%} - rebalancear',
                'banker_pct': banker_pct,
                'player_pct': player_pct
            }

        return {
            'prediction': None,
            'confidence': 0.50,
            'reason': 'Estatisticamente balanceado',
            'banker_pct': banker_pct,
            'player_pct': player_pct
        }

    def check_big_road_confluence(self, analyses: Dict) -> Dict:
        """
        VERIFICA CONFLUÊNCIA ENTRE OS 5 INDICADORES DO BIG ROAD
        """

        logger.info("🎯 Verificando confluência Big Road...")

        # Extrair predições
        predictions = {
            'vertical': analyses['vertical'].get('prediction'),
            'horizontal': analyses['horizontal'].get('prediction'),
            'column': analyses['column'].get('prediction'),
            'patterns': analyses['patterns'].get('prediction'),
            'statistics': analyses['statistics'].get('prediction')
        }

        # Extrair confianças
        confidences = {
            'vertical': analyses['vertical'].get('confidence', 0),
            'horizontal': analyses['horizontal'].get('confidence', 0),
            'column': analyses['column'].get('confidence', 0),
            'patterns': analyses['patterns'].get('confidence', 0),
            'statistics': analyses['statistics'].get('confidence', 0)
        }

        # Contar votos
        banker_votes = sum(1 for p in predictions.values() if p == 'BANKER')
        player_votes = sum(1 for p in predictions.values() if p == 'PLAYER')
        null_votes = sum(1 for p in predictions.values() if p is None)

        total_valid = banker_votes + player_votes

        # CONFLUÊNCIA TOTAL (100% - todos concordam)
        if banker_votes == 5:
            avg_confidence = np.mean([c for c in confidences.values() if c > 0])

            return {
                'prediction': 'BANKER',
                'confidence': avg_confidence,
                'level': 'TOTAL',
                'votes': f'5/5 BANKER',
                'details': {
                    'banker_votes': banker_votes,
                    'player_votes': player_votes,
                    'null_votes': null_votes,
                    'indicators': predictions
                }
            }

        elif player_votes == 5:
            avg_confidence = np.mean([c for c in confidences.values() if c > 0])

            return {
                'prediction': 'PLAYER',
                'confidence': avg_confidence,
                'level': 'TOTAL',
                'votes': f'5/5 PLAYER',
                'details': {
                    'banker_votes': banker_votes,
                    'player_votes': player_votes,
                    'null_votes': null_votes,
                    'indicators': predictions
                }
            }

        # CONFLUÊNCIA FORTE (80% - 4 de 5) - ACEITAR COMO VÁLIDA
        elif banker_votes >= 4 and total_valid >= 4:
            # Calcular confiança ponderada
            weighted_conf = self._calculate_weighted_confidence(predictions, confidences, 'BANKER')

            return {
                'prediction': 'BANKER',
                'confidence': weighted_conf * 0.85,  # Reduz 15% por não ser unânime
                'level': 'FORTE',
                'votes': f'{banker_votes}/5 BANKER',
                'details': {
                    'banker_votes': banker_votes,
                    'player_votes': player_votes,
                    'null_votes': null_votes,
                    'indicators': predictions
                }
            }

        elif player_votes >= 4 and total_valid >= 4:
            weighted_conf = self._calculate_weighted_confidence(predictions, confidences, 'PLAYER')

            return {
                'prediction': 'PLAYER',
                'confidence': weighted_conf * 0.85,
                'level': 'FORTE',
                'votes': f'{player_votes}/5 PLAYER',
                'details': {
                    'banker_votes': banker_votes,
                    'player_votes': player_votes,
                    'null_votes': null_votes,
                    'indicators': predictions
                }
            }

        # CONFLUÊNCIA MODERADA (60% - 3 de 5)
        elif banker_votes >= 3 and total_valid >= 3:
            weighted_conf = self._calculate_weighted_confidence(predictions, confidences, 'BANKER')

            return {
                'prediction': 'BANKER',
                'confidence': weighted_conf * 0.75,  # Reduz 25%
                'level': 'MODERADA',
                'votes': f'{banker_votes}/5 BANKER',
                'details': {
                    'banker_votes': banker_votes,
                    'player_votes': player_votes,
                    'null_votes': null_votes,
                    'indicators': predictions
                }
            }

        elif player_votes >= 3 and total_valid >= 3:
            weighted_conf = self._calculate_weighted_confidence(predictions, confidences, 'PLAYER')

            return {
                'prediction': 'PLAYER',
                'confidence': weighted_conf * 0.75,
                'level': 'MODERADA',
                'votes': f'{player_votes}/5 PLAYER',
                'details': {
                    'banker_votes': banker_votes,
                    'player_votes': player_votes,
                    'null_votes': null_votes,
                    'indicators': predictions
                }
            }

        # SEM CONFLUÊNCIA
        return {
            'prediction': None,
            'confidence': 0.0,
            'level': 'NENHUMA',
            'votes': f'{banker_votes} BANKER vs {player_votes} PLAYER',
            'details': {
                'banker_votes': banker_votes,
                'player_votes': player_votes,
                'null_votes': null_votes,
                'indicators': predictions
            }
        }

    def _calculate_weighted_confidence(self, predictions: Dict, confidences: Dict, target: str) -> float:
        """
        Calcula confiança ponderada para um sinal específico
        """

        total_weight = 0
        weighted_sum = 0

        for indicator, prediction in predictions.items():
            if prediction == target:
                weight = self.weights.get(f"{indicator}_pattern", self.weights.get(indicator, 0.20))
                confidence = confidences.get(indicator, 0)

                weighted_sum += weight * confidence
                total_weight += weight

        if total_weight == 0:
            return 0.0

        return weighted_sum / total_weight

    def _build_columns(self, sequence: List[str]) -> List[List[str]]:
        """
        Constrói estrutura de colunas do Big Road
        """

        if not sequence:
            return []

        columns = []
        current_column = [sequence[0]]

        for i in range(1, len(sequence)):
            if sequence[i] == current_column[0]:
                # Mesmo tipo - adiciona na coluna
                current_column.append(sequence[i])
            else:
                # Tipo diferente - nova coluna
                columns.append(current_column)
                current_column = [sequence[i]]

        # Adicionar última coluna
        if current_column:
            columns.append(current_column)

        return columns

    def _empty_analysis(self) -> BigRoadAnalysis:
        """Retorna análise vazia"""
        return BigRoadAnalysis(
            sequence=[],
            vertical_analysis={'prediction': None, 'confidence': 0.0},
            horizontal_analysis={'prediction': None, 'confidence': 0.0},
            column_analysis={'prediction': None, 'confidence': 0.0},
            pattern_analysis={'prediction': None, 'confidence': 0.0},
            statistical_analysis={'prediction': None, 'confidence': 0.0},
            confluence_prediction=None,
            confluence_confidence=0.0,
            confluence_details={}
        )

    def format_big_road_report(self, analysis: BigRoadAnalysis) -> str:
        """
        Formata relatório completo da análise Big Road
        """

        if not analysis.sequence:
            return "⚠️ Big Road: Dados insuficientes"

        report = f"""
╔════════════════════════════════════════════════════════════╗
║            📊 ANÁLISE BIG ROAD - CONFLUÊNCIA               ║
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║  Resultados analisados: {len(analysis.sequence):>34} ║
║                                                            ║
╠════════════════════════════════════════════════════════════╣
║  INDICADORES DO BIG ROAD:                                  ║
╠════════════════════════════════════════════════════════════╣
"""

        # Vertical
        vert = analysis.vertical_analysis
        status = "✅" if vert.get('prediction') == analysis.confluence_prediction else "⚪"
        pred_v = vert.get('prediction') or 'N/A'
        conf_v = vert.get('confidence', 0)*100
        report += f"║  {status} Vertical:   {pred_v:>8} ({conf_v:>3.0f}%)              ║\n"

        # Horizontal
        horiz = analysis.horizontal_analysis
        status = "✅" if horiz.get('prediction') == analysis.confluence_prediction else "⚪"
        pred_h = horiz.get('prediction') or 'N/A'
        conf_h = horiz.get('confidence', 0)*100
        report += f"║  {status} Horizontal: {pred_h:>8} ({conf_h:>3.0f}%)              ║\n"

        # Colunas
        col = analysis.column_analysis
        status = "✅" if col.get('prediction') == analysis.confluence_prediction else "⚪"
        pred_c = col.get('prediction') or 'N/A'
        conf_c = col.get('confidence', 0)*100
        report += f"║  {status} Colunas:    {pred_c:>8} ({conf_c:>3.0f}%)              ║\n"

        # Padrões
        pat = analysis.pattern_analysis
        status = "✅" if pat.get('prediction') == analysis.confluence_prediction else "⚪"
        pred_p = pat.get('prediction') or 'N/A'
        conf_p = pat.get('confidence', 0)*100
        report += f"║  {status} Padrões:    {pred_p:>8} ({conf_p:>3.0f}%)              ║\n"

        # Estatística
        stat = analysis.statistical_analysis
        status = "✅" if stat.get('prediction') == analysis.confluence_prediction else "⚪"
        pred_s = stat.get('prediction') or 'N/A'
        conf_s = stat.get('confidence', 0)*100
        report += f"║  {status} Estatística:{pred_s:>8} ({conf_s:>3.0f}%)              ║\n"

        # Confluência
        if analysis.confluence_prediction:
            level = analysis.confluence_details.get('level', 'DESCONHECIDO')
            votes = analysis.confluence_details.get('votes', '')

            report += f"""╠════════════════════════════════════════════════════════════╣
║  🎯 CONFLUÊNCIA BIG ROAD                                   ║
╠════════════════════════════════════════════════════════════╣
║  Predição: {analysis.confluence_prediction:^47} ║
║  Confiança: {analysis.confluence_confidence*100:>45.1f}% ║
║  Nível: {level:^50} ║
║  Votos: {votes:^50} ║
╚════════════════════════════════════════════════════════════╝
"""
        else:
            report += f"""╠════════════════════════════════════════════════════════════╣
║  ⏳ AGUARDANDO CONFLUÊNCIA BIG ROAD                        ║
╠════════════════════════════════════════════════════════════╣
║  Motivo: Indicadores divergentes                           ║
║  {analysis.confluence_details.get('votes', ''):^57} ║
╚════════════════════════════════════════════════════════════╝
"""

        return report


# Teste
if __name__ == "__main__":
    # Simular sequência com dragon
    test_sequence = [
        'BANKER', 'BANKER', 'PLAYER', 'PLAYER', 'BANKER',
        'BANKER', 'BANKER', 'BANKER', 'BANKER', 'BANKER',
        'BANKER', 'BANKER'  # Dragon de 8 BANKERs
    ]

    analyzer = BigRoadAnalyzer()
    analysis = analyzer.analyze_big_road(test_sequence)

    print(analyzer.format_big_road_report(analysis))

    if analysis.confluence_prediction:
        print(f"\n🎯 Big Road indica: {analysis.confluence_prediction}")
        print(f"   Confiança: {analysis.confluence_confidence*100:.1f}%")
        print(f"   Nível: {analysis.confluence_details.get('level')}")
