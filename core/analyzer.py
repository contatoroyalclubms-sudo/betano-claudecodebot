"""
Analisador de Padrões - SIMPLES E EFICAZ
Foco em padrões que REALMENTE funcionam
"""

import logging
from typing import List, Dict, Optional
from collections import deque
from dataclasses import dataclass
from datetime import datetime

logger = logging.getLogger(__name__)


@dataclass
class GameResult:
    """Resultado de uma rodada"""
    outcome: str  # 'PLAYER', 'BANKER', 'TIE'
    timestamp: datetime
    table_id: str
    round_number: int


@dataclass
class Pattern:
    """Padrão detectado"""
    type: str
    confidence: float
    prediction: str
    details: Dict


class PatternAnalyzer:
    """
    Analisador de padrões com foco em RESULTADOS
    """

    def __init__(self, history_size: int = 50):
        self.history = deque(maxlen=history_size)
        self.stats = {
            'total_rounds': 0,
            'player_wins': 0,
            'banker_wins': 0,
            'ties': 0
        }

    def add_result(self, result: GameResult):
        """Adiciona resultado ao histórico"""

        self.history.append(result)

        # Atualizar estatísticas
        self.stats['total_rounds'] += 1

        if result.outcome == 'PLAYER':
            self.stats['player_wins'] += 1
        elif result.outcome == 'BANKER':
            self.stats['banker_wins'] += 1
        elif result.outcome == 'TIE':
            self.stats['ties'] += 1

    def get_last_n(self, n: int) -> List[str]:
        """Retorna últimos N resultados"""
        return [r.outcome for r in list(self.history)[-n:]]

    def detect_streak(self) -> Optional[Pattern]:
        """
        Detecta sequências (streaks)
        3+ resultados iguais seguidos = oportunidade de reversão
        """

        if len(self.history) < 3:
            return None

        last_results = self.get_last_n(10)

        # Contar sequência atual
        current = last_results[-1]
        streak_count = 1

        for i in range(len(last_results) - 2, -1, -1):
            if last_results[i] == current:
                streak_count += 1
            else:
                break

        # Se streak >= 3, sinalizar reversão
        if streak_count >= 3 and current in ['PLAYER', 'BANKER']:

            # Calcular confiança baseado no tamanho do streak
            base_confidence = 60
            streak_bonus = (streak_count - 3) * 5  # +5% por cada resultado adicional
            confidence = min(base_confidence + streak_bonus, 85)  # Max 85%

            prediction = 'BANKER' if current == 'PLAYER' else 'PLAYER'

            return Pattern(
                type='STREAK_REVERSAL',
                confidence=confidence,
                prediction=prediction,
                details={
                    'streak_length': streak_count,
                    'streak_side': current,
                    'last_10': ''.join([r[0] for r in last_results])  # P ou B
                }
            )

        return None

    def detect_zigzag(self) -> Optional[Pattern]:
        """
        Detecta padrão ZigZag (alternância)
        P-B-P-B = provável continuar alternando
        """

        if len(self.history) < 4:
            return None

        last_results = self.get_last_n(6)

        # Verificar alternância
        alternating = True
        for i in range(len(last_results) - 1):
            if last_results[i] == last_results[i + 1]:
                alternating = False
                break

        if alternating and len(last_results) >= 4:

            current = last_results[-1]
            prediction = 'BANKER' if current == 'PLAYER' else 'PLAYER'

            # Confiança baseada em quantas alternâncias
            confidence = 55 + (len(last_results) * 3)  # +3% por alternância

            return Pattern(
                type='ZIGZAG',
                confidence=min(confidence, 75),
                prediction=prediction,
                details={
                    'alternations': len(last_results),
                    'pattern': ''.join([r[0] for r in last_results])
                }
            )

        return None

    def detect_double_pattern(self) -> Optional[Pattern]:
        """
        Detecta padrão de doubles (PP-BB-PP-BB)
        """

        if len(self.history) < 6:
            return None

        last_results = self.get_last_n(8)

        # Verificar padrão PP-BB
        pattern_found = False

        for i in range(0, len(last_results) - 1, 2):
            if i + 3 < len(last_results):
                if (last_results[i] == last_results[i + 1] and
                        last_results[i + 2] == last_results[i + 3] and
                        last_results[i] != last_results[i + 2]):
                    pattern_found = True
                    break

        if pattern_found:

            # Último par
            if last_results[-1] == last_results[-2]:
                prediction = 'BANKER' if last_results[-1] == 'PLAYER' else 'PLAYER'
            else:
                prediction = last_results[-1]  # Continuar o double

            return Pattern(
                type='DOUBLE',
                confidence=68,
                prediction=prediction,
                details={
                    'pattern': ''.join([r[0] for r in last_results])
                }
            )

        return None

    def statistical_analysis(self) -> Optional[Pattern]:
        """
        Análise estatística simples
        Se um lado está muito desbalanceado, apostar no outro
        """

        if self.stats['total_rounds'] < 10:
            return None

        total = self.stats['player_wins'] + self.stats['banker_wins']

        if total == 0:
            return None

        player_ratio = self.stats['player_wins'] / total
        banker_ratio = self.stats['banker_wins'] / total

        # Se um lado tem > 65%, apostar no outro (teoria da regressão à média)
        if player_ratio > 0.65:
            confidence = 55 + ((player_ratio - 0.65) * 50)
            return Pattern(
                type='STATISTICAL_REBALANCE',
                confidence=min(confidence, 70),
                prediction='BANKER',
                details={
                    'player_ratio': round(player_ratio * 100, 1),
                    'banker_ratio': round(banker_ratio * 100, 1),
                    'total_rounds': total
                }
            )

        elif banker_ratio > 0.65:
            confidence = 55 + ((banker_ratio - 0.65) * 50)
            return Pattern(
                type='STATISTICAL_REBALANCE',
                confidence=min(confidence, 70),
                prediction='PLAYER',
                details={
                    'player_ratio': round(player_ratio * 100, 1),
                    'banker_ratio': round(banker_ratio * 100, 1),
                    'total_rounds': total
                }
            )

        return None

    def analyze(self) -> List[Pattern]:
        """
        Executa todas as análises e retorna padrões encontrados
        """

        patterns = []

        # Detectar streak
        streak = self.detect_streak()
        if streak:
            patterns.append(streak)

        # Detectar zigzag
        zigzag = self.detect_zigzag()
        if zigzag:
            patterns.append(zigzag)

        # Detectar double
        double = self.detect_double_pattern()
        if double:
            patterns.append(double)

        # Análise estatística
        stats = self.statistical_analysis()
        if stats:
            patterns.append(stats)

        return patterns

    def get_best_signal(self, min_confidence: float = 65) -> Optional[Pattern]:
        """
        Retorna o melhor sinal baseado em confiança
        """

        patterns = self.analyze()

        if not patterns:
            return None

        # Filtrar por confiança mínima
        valid_patterns = [p for p in patterns if p.confidence >= min_confidence]

        if not valid_patterns:
            return None

        # Retornar o de maior confiança
        best = max(valid_patterns, key=lambda p: p.confidence)

        logger.info(f"🎯 MELHOR SINAL: {best.type} | {best.prediction} | {best.confidence:.1f}%")

        return best

    def get_stats_summary(self) -> Dict:
        """Retorna resumo das estatísticas"""

        total = self.stats['player_wins'] + self.stats['banker_wins']

        return {
            'total_rounds': self.stats['total_rounds'],
            'player_wins': self.stats['player_wins'],
            'banker_wins': self.stats['banker_wins'],
            'ties': self.stats['ties'],
            'player_ratio': round((self.stats['player_wins'] / total * 100) if total > 0 else 0, 1),
            'banker_ratio': round((self.stats['banker_wins'] / total * 100) if total > 0 else 0, 1),
            'last_10': ''.join([r.outcome[0] for r in list(self.history)[-10:]]) if self.history else ''
        }


# ===== TESTES =====
if __name__ == "__main__":

    logging.basicConfig(level=logging.INFO)

    # Simular resultados
    analyzer = PatternAnalyzer()

    test_results = [
        ('PLAYER', 1), ('PLAYER', 2), ('PLAYER', 3), ('PLAYER', 4),  # Streak de 4
        ('BANKER', 5), ('BANKER', 6),  # Reversão
        ('PLAYER', 7), ('BANKER', 8), ('PLAYER', 9), ('BANKER', 10),  # ZigZag
    ]

    for outcome, round_num in test_results:
        result = GameResult(
            outcome=outcome,
            timestamp=datetime.now(),
            table_id='TEST',
            round_number=round_num
        )
        analyzer.add_result(result)

    # Testar detecção
    print("\n📊 ESTATÍSTICAS:")
    print(analyzer.get_stats_summary())

    print("\n🔍 PADRÕES DETECTADOS:")
    patterns = analyzer.analyze()

    for pattern in patterns:
        print(f"\n  Tipo: {pattern.type}")
        print(f"  Predição: {pattern.prediction}")
        print(f"  Confiança: {pattern.confidence:.1f}%")
        print(f"  Detalhes: {pattern.details}")

    print("\n🎯 MELHOR SINAL:")
    best = analyzer.get_best_signal(min_confidence=60)

    if best:
        print(f"  {best.type} → {best.prediction} ({best.confidence:.1f}%)")
    else:
        print("  Nenhum sinal válido")
