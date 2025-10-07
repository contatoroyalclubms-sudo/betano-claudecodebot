"""
🎯 DETECTOR DE PADRÕES ESPECÍFICOS EVOLUTION GAMING
Padrões únicos observados no Baccarat A Evolution
"""

import logging
from typing import Dict, List, Optional
from collections import deque
from dataclasses import dataclass

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class EvolutionPattern:
    """Padrão específico do Evolution"""
    name: str
    detected: bool
    prediction: Optional[str]
    confidence: float
    description: str
    data: Dict


class EvolutionPatternDetector:
    """
    DETECTOR DE PADRÕES EVOLUTION GAMING
    Padrões observados especificamente no Baccarat A
    """

    def __init__(self):
        self.min_data_points = 10

    def detect_all_patterns(self, sequence: List[str]) -> Dict[str, EvolutionPattern]:
        """
        Detecta TODOS os padrões Evolution conhecidos
        """

        if len(sequence) < self.min_data_points:
            logger.warning(f"Dados insuficientes: {len(sequence)}/{self.min_data_points}")
            return {}

        patterns = {
            'dragon_tail': self.detect_dragon_tail(sequence),
            'double_dragon': self.detect_double_dragon(sequence),
            'ping_pong': self.detect_ping_pong(sequence),
            'strong_streak': self.detect_strong_streak(sequence),
            'perfect_zigzag': self.detect_perfect_zigzag(sequence),
            'triple_pattern': self.detect_triple_pattern(sequence),
            'break_point': self.detect_break_point(sequence),
            'trend_reversal': self.detect_trend_reversal(sequence),
            'balance_point': self.detect_balance_point(sequence),
            'momentum_shift': self.detect_momentum_shift(sequence)
        }

        # Filtrar apenas padrões detectados
        detected = {k: v for k, v in patterns.items() if v.detected}

        if detected:
            logger.info(f"🎯 {len(detected)} padrão(ões) Evolution detectado(s)!")

        return detected

    def detect_dragon_tail(self, sequence: List[str]) -> EvolutionPattern:
        """
        DRAGON TAIL: 7+ resultados consecutivos iguais
        Probabilidade alta de reversão
        """

        if len(sequence) < 7:
            return EvolutionPattern(
                name='DRAGON_TAIL',
                detected=False,
                prediction=None,
                confidence=0.0,
                description='Sequência muito curta',
                data={}
            )

        # Contar streak atual
        current_streak = 1
        last_result = sequence[-1]

        for i in range(len(sequence) - 2, -1, -1):
            if sequence[i] == last_result:
                current_streak += 1
            else:
                break

        if current_streak >= 7:
            # Dragon detectado!
            opposite = 'PLAYER' if last_result == 'BANKER' else 'BANKER'

            # Confiança aumenta com tamanho do streak
            base_confidence = 0.75
            streak_bonus = (current_streak - 7) * 0.03
            confidence = min(base_confidence + streak_bonus, 0.95)

            return EvolutionPattern(
                name='DRAGON_TAIL',
                detected=True,
                prediction=opposite,
                confidence=confidence,
                description=f"Dragon de {current_streak}x {last_result} - Reverter para {opposite}",
                data={
                    'streak_length': current_streak,
                    'streak_type': last_result,
                    'recommendation': f'Apostar {opposite}'
                }
            )

        return EvolutionPattern(
            name='DRAGON_TAIL',
            detected=False,
            prediction=None,
            confidence=0.0,
            description=f'Streak de apenas {current_streak}',
            data={'streak_length': current_streak}
        )

    def detect_double_dragon(self, sequence: List[str]) -> EvolutionPattern:
        """
        DOUBLE DRAGON: 2 streaks longos seguidos do mesmo lado
        Ex: BBBBB BBBBB (após pausa curta)
        """

        if len(sequence) < 14:
            return EvolutionPattern('DOUBLE_DRAGON', False, None, 0.0, 'Sequência curta', {})

        # Procurar por 2 streaks de 5+ separados por 1-2 resultados
        windows = []

        for i in range(len(sequence) - 5):
            # Verificar se próximos 5 são iguais
            window = sequence[i:i+5]
            if len(set(window)) == 1:  # Todos iguais
                windows.append((i, window[0]))

        # Verificar se há 2 streaks próximos
        for i in range(len(windows) - 1):
            start1, type1 = windows[i]
            start2, type2 = windows[i + 1]

            gap = start2 - start1 - 5

            if gap <= 3 and type1 == type2:
                # Double Dragon detectado!
                opposite = 'PLAYER' if type1 == 'BANKER' else 'BANKER'

                return EvolutionPattern(
                    name='DOUBLE_DRAGON',
                    detected=True,
                    prediction=opposite,
                    confidence=0.82,
                    description=f"Dois dragões de {type1} - Reverter para {opposite}",
                    data={
                        'dragon_type': type1,
                        'gap': gap,
                        'recommendation': f'Apostar {opposite}'
                    }
                )

        return EvolutionPattern('DOUBLE_DRAGON', False, None, 0.0, 'Não detectado', {})

    def detect_ping_pong(self, sequence: List[str]) -> EvolutionPattern:
        """
        PING PONG: Alternância perfeita P-B-P-B por 6+ vezes
        """

        if len(sequence) < 6:
            return EvolutionPattern('PING_PONG', False, None, 0.0, 'Sequência curta', {})

        # Verificar alternância nos últimos resultados
        alternating = 0

        for i in range(len(sequence) - 1, 0, -1):
            if sequence[i] != sequence[i - 1]:
                alternating += 1
            else:
                break

        if alternating >= 6:
            # Ping Pong detectado - continua alternando
            last = sequence[-1]
            next_prediction = 'PLAYER' if last == 'BANKER' else 'BANKER'

            return EvolutionPattern(
                name='PING_PONG',
                detected=True,
                prediction=next_prediction,
                confidence=0.72,
                description=f"Ping Pong de {alternating} alternâncias - Continuar para {next_prediction}",
                data={
                    'alternations': alternating,
                    'recommendation': f'Apostar {next_prediction}'
                }
            )

        return EvolutionPattern('PING_PONG', False, None, 0.0, f'Apenas {alternating} alternâncias', {})

    def detect_strong_streak(self, sequence: List[str]) -> EvolutionPattern:
        """
        STRONG STREAK: 4-6 consecutivos (não Dragon ainda)
        """

        if len(sequence) < 4:
            return EvolutionPattern('STRONG_STREAK', False, None, 0.0, 'Sequência curta', {})

        current_streak = 1
        last_result = sequence[-1]

        for i in range(len(sequence) - 2, -1, -1):
            if sequence[i] == last_result:
                current_streak += 1
            else:
                break

        if 4 <= current_streak < 7:
            # Streak forte mas não Dragon
            opposite = 'PLAYER' if last_result == 'BANKER' else 'BANKER'
            confidence = 0.60 + (current_streak - 4) * 0.05

            return EvolutionPattern(
                name='STRONG_STREAK',
                detected=True,
                prediction=opposite,
                confidence=confidence,
                description=f"Streak forte de {current_streak}x {last_result} - Possível reversão",
                data={
                    'streak_length': current_streak,
                    'streak_type': last_result
                }
            )

        return EvolutionPattern('STRONG_STREAK', False, None, 0.0, 'Streak fraco', {})

    def detect_perfect_zigzag(self, sequence: List[str]) -> EvolutionPattern:
        """
        PERFECT ZIGZAG: Alternância 100% perfeita por 8+ rodadas
        """

        if len(sequence) < 8:
            return EvolutionPattern('PERFECT_ZIGZAG', False, None, 0.0, 'Sequência curta', {})

        # Verificar se últimas 8 alternam perfeitamente
        last_8 = sequence[-8:]

        perfect = all(
            last_8[i] != last_8[i + 1]
            for i in range(len(last_8) - 1)
        )

        if perfect:
            last = sequence[-1]
            next_pred = 'PLAYER' if last == 'BANKER' else 'BANKER'

            return EvolutionPattern(
                name='PERFECT_ZIGZAG',
                detected=True,
                prediction=next_pred,
                confidence=0.78,
                description=f"Zigzag perfeito - Próximo {next_pred}",
                data={
                    'pattern_length': 8,
                    'recommendation': f'Apostar {next_pred}'
                }
            )

        return EvolutionPattern('PERFECT_ZIGZAG', False, None, 0.0, 'Zigzag imperfeito', {})

    def detect_triple_pattern(self, sequence: List[str]) -> EvolutionPattern:
        """
        TRIPLE PATTERN: BBB-PPP-BBB (trincas alternadas)
        """

        if len(sequence) < 9:
            return EvolutionPattern('TRIPLE_PATTERN', False, None, 0.0, 'Sequência curta', {})

        last_9 = sequence[-9:]

        # Verificar padrão XXX-YYY-XXX
        if (last_9[0] == last_9[1] == last_9[2] and
            last_9[3] == last_9[4] == last_9[5] and
            last_9[6] == last_9[7] == last_9[8] and
            last_9[0] != last_9[3] and
            last_9[0] == last_9[6]):

            # Triple detectado - próximo deve ser oposto
            opposite = 'PLAYER' if last_9[8] == 'BANKER' else 'BANKER'

            return EvolutionPattern(
                name='TRIPLE_PATTERN',
                detected=True,
                prediction=opposite,
                confidence=0.70,
                description=f"Triple pattern detectado - Próximo {opposite}",
                data={
                    'pattern': f"{last_9[0]}3-{last_9[3]}3-{last_9[6]}3"
                }
            )

        return EvolutionPattern('TRIPLE_PATTERN', False, None, 0.0, 'Padrão não encontrado', {})

    def detect_break_point(self, sequence: List[str]) -> EvolutionPattern:
        """
        BREAK POINT: Após longo domínio de um lado (70%+), ponto de quebra
        """

        if len(sequence) < 20:
            return EvolutionPattern('BREAK_POINT', False, None, 0.0, 'Dados insuficientes', {})

        last_20 = sequence[-20:]

        banker_count = last_20.count('BANKER')
        player_count = last_20.count('PLAYER')

        banker_pct = banker_count / 20
        player_pct = player_count / 20

        if banker_pct >= 0.70:
            # Banker dominante - possível quebra para Player
            return EvolutionPattern(
                name='BREAK_POINT',
                detected=True,
                prediction='PLAYER',
                confidence=0.68,
                description=f"Banker dominou {banker_pct:.0%} - Possível quebra para Player",
                data={
                    'dominant_side': 'BANKER',
                    'dominance': banker_pct
                }
            )
        elif player_pct >= 0.70:
            # Player dominante - possível quebra para Banker
            return EvolutionPattern(
                name='BREAK_POINT',
                detected=True,
                prediction='BANKER',
                confidence=0.68,
                description=f"Player dominou {player_pct:.0%} - Possível quebra para Banker",
                data={
                    'dominant_side': 'PLAYER',
                    'dominance': player_pct
                }
            )

        return EvolutionPattern('BREAK_POINT', False, None, 0.0, 'Equilíbrio', {})

    def detect_trend_reversal(self, sequence: List[str]) -> EvolutionPattern:
        """
        TREND REVERSAL: Mudança de tendência detectada
        """

        if len(sequence) < 15:
            return EvolutionPattern('TREND_REVERSAL', False, None, 0.0, 'Dados insuficientes', {})

        # Analisar últimos 15 vs 10 anteriores
        last_10 = sequence[-10:]
        prev_10 = sequence[-20:-10] if len(sequence) >= 20 else []

        if not prev_10:
            return EvolutionPattern('TREND_REVERSAL', False, None, 0.0, 'Histórico curto', {})

        # Contar tendências
        last_banker = last_10.count('BANKER') / len(last_10)
        prev_banker = prev_10.count('BANKER') / len(prev_10)

        reversal_threshold = 0.40

        if prev_banker >= 0.60 and last_banker <= 0.40:
            # Reversão de Banker para Player
            return EvolutionPattern(
                name='TREND_REVERSAL',
                detected=True,
                prediction='PLAYER',
                confidence=0.65,
                description="Tendência reverteu de Banker para Player",
                data={
                    'previous_trend': 'BANKER',
                    'new_trend': 'PLAYER'
                }
            )
        elif prev_banker <= 0.40 and last_banker >= 0.60:
            # Reversão de Player para Banker
            return EvolutionPattern(
                name='TREND_REVERSAL',
                detected=True,
                prediction='BANKER',
                confidence=0.65,
                description="Tendência reverteu de Player para Banker",
                data={
                    'previous_trend': 'PLAYER',
                    'new_trend': 'BANKER'
                }
            )

        return EvolutionPattern('TREND_REVERSAL', False, None, 0.0, 'Sem reversão', {})

    def detect_balance_point(self, sequence: List[str]) -> EvolutionPattern:
        """
        BALANCE POINT: Quando Banker e Player estão muito equilibrados
        Tende a quebrar para um lado
        """

        if len(sequence) < 30:
            return EvolutionPattern('BALANCE_POINT', False, None, 0.0, 'Dados insuficientes', {})

        banker_count = sequence.count('BANKER')
        player_count = sequence.count('PLAYER')
        total = len(sequence)

        balance = abs(banker_count - player_count) / total

        if balance <= 0.10:  # 10% de diferença ou menos
            # Muito equilibrado - tende a desbalancear
            # Prever lado com menos
            prediction = 'BANKER' if banker_count < player_count else 'PLAYER'

            return EvolutionPattern(
                name='BALANCE_POINT',
                detected=True,
                prediction=prediction,
                confidence=0.62,
                description=f"Equilíbrio detectado ({balance:.1%}) - Desbalancear para {prediction}",
                data={
                    'banker_count': banker_count,
                    'player_count': player_count,
                    'balance_level': balance
                }
            )

        return EvolutionPattern('BALANCE_POINT', False, None, 0.0, 'Desbalanceado', {})

    def detect_momentum_shift(self, sequence: List[str]) -> EvolutionPattern:
        """
        MOMENTUM SHIFT: Mudança de momentum nas últimas 5 rodadas
        """

        if len(sequence) < 10:
            return EvolutionPattern('MOMENTUM_SHIFT', False, None, 0.0, 'Dados insuficientes', {})

        last_5 = sequence[-5:]
        prev_5 = sequence[-10:-5]

        last_banker = last_5.count('BANKER')
        prev_banker = prev_5.count('BANKER')

        # Detectar shift
        if prev_banker <= 1 and last_banker >= 4:
            # Momentum mudou para Banker
            return EvolutionPattern(
                name='MOMENTUM_SHIFT',
                detected=True,
                prediction='BANKER',
                confidence=0.67,
                description="Momentum mudou para Banker",
                data={
                    'shift': 'para BANKER',
                    'strength': last_banker / 5
                }
            )
        elif prev_banker >= 4 and last_banker <= 1:
            # Momentum mudou para Player
            return EvolutionPattern(
                name='MOMENTUM_SHIFT',
                detected=True,
                prediction='PLAYER',
                confidence=0.67,
                description="Momentum mudou para Player",
                data={
                    'shift': 'para PLAYER',
                    'strength': (5 - last_banker) / 5
                }
            )

        return EvolutionPattern('MOMENTUM_SHIFT', False, None, 0.0, 'Sem mudança', {})


# Teste
if __name__ == "__main__":
    # Simular sequência com Dragon
    test_sequence = [
        'BANKER', 'PLAYER', 'BANKER', 'BANKER', 'BANKER',
        'BANKER', 'BANKER', 'BANKER', 'BANKER', 'BANKER'
    ]

    detector = EvolutionPatternDetector()
    patterns = detector.detect_all_patterns(test_sequence)

    print(f"\n🎯 Padrões detectados: {len(patterns)}\n")

    for name, pattern in patterns.items():
        print(f"✅ {pattern.name}")
        print(f"   Predição: {pattern.prediction}")
        print(f"   Confiança: {pattern.confidence:.1%}")
        print(f"   Descrição: {pattern.description}\n")
