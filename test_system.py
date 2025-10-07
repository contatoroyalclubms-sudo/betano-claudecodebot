"""
Script de Teste do Sistema
Valida todos os componentes antes do uso real
"""

import asyncio
import logging
from datetime import datetime
from core.analyzer import PatternAnalyzer, GameResult, Pattern
from core.telegram_bot import TelegramSignaler
import sys

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)

logger = logging.getLogger(__name__)


async def test_analyzer():
    """Testa o analisador de padrões"""

    logger.info("=" * 60)
    logger.info("🧪 TESTE 1: ANALISADOR DE PADRÕES")
    logger.info("=" * 60)

    analyzer = PatternAnalyzer()

    # Teste 1: Streak Reversal
    logger.info("\n📊 Teste 1.1: STREAK REVERSAL")
    results_streak = [
        ('PLAYER', 1), ('PLAYER', 2), ('PLAYER', 3), ('PLAYER', 4)
    ]

    for outcome, num in results_streak:
        analyzer.add_result(GameResult(outcome, datetime.now(), 'TEST', num))

    pattern = analyzer.detect_streak()
    if pattern:
        logger.info(f"✅ STREAK detectado: {pattern.prediction} (Confiança: {pattern.confidence}%)")
        assert pattern.prediction == 'BANKER', "Erro: Deveria prever BANKER"
        assert pattern.confidence >= 60, "Erro: Confiança muito baixa"
    else:
        logger.error("❌ STREAK não detectado")
        return False

    # Teste 2: ZigZag
    logger.info("\n📊 Teste 1.2: ZIGZAG")
    analyzer2 = PatternAnalyzer()
    results_zigzag = [
        ('PLAYER', 1), ('BANKER', 2), ('PLAYER', 3), ('BANKER', 4), ('PLAYER', 5)
    ]

    for outcome, num in results_zigzag:
        analyzer2.add_result(GameResult(outcome, datetime.now(), 'TEST', num))

    pattern = analyzer2.detect_zigzag()
    if pattern:
        logger.info(f"✅ ZIGZAG detectado: {pattern.prediction} (Confiança: {pattern.confidence}%)")
        assert pattern.prediction == 'BANKER', "Erro: Deveria prever BANKER"
    else:
        logger.error("❌ ZIGZAG não detectado")
        return False

    # Teste 3: Estatísticas
    logger.info("\n📊 Teste 1.3: ESTATÍSTICAS")
    stats = analyzer.get_stats_summary()
    logger.info(f"✅ Estatísticas: {stats}")

    logger.info("\n✅ TESTE 1: APROVADO\n")
    return True


async def test_telegram(token: str = None, chat_id: str = None):
    """Testa bot Telegram"""

    logger.info("=" * 60)
    logger.info("🧪 TESTE 2: BOT TELEGRAM")
    logger.info("=" * 60)

    if not token or not chat_id:
        logger.warning("⚠️ TELEGRAM_BOT_TOKEN ou CHAT_ID não configurado")
        logger.info("📝 Configure no .env para testar o bot")
        logger.info("✅ TESTE 2: PULADO\n")
        return True

    try:
        signaler = TelegramSignaler(token, chat_id)

        # Teste 1: Mensagem de startup
        logger.info("\n📤 Enviando mensagem de teste...")
        await signaler.send_startup_message()

        # Teste 2: Sinal de teste
        logger.info("📤 Enviando sinal de teste...")
        test_pattern = Pattern(
            type="STREAK_REVERSAL",
            confidence=78.5,
            prediction="BANKER",
            details={
                'streak_length': 4,
                'streak_side': 'PLAYER',
                'last_10': 'PPPPBBPBPB'
            }
        )

        await signaler.send_signal(test_pattern)

        # Teste 3: Estatísticas
        logger.info("📤 Enviando estatísticas de teste...")
        test_stats = {
            'total_rounds': 20,
            'player_wins': 8,
            'banker_wins': 10,
            'ties': 2,
            'player_ratio': 44.4,
            'banker_ratio': 55.6,
            'last_10': 'PBPBBBPPBT'
        }

        await signaler.send_stats(test_stats)

        logger.info("\n✅ TESTE 2: APROVADO")
        logger.info("📱 Verifique seu Telegram!\n")
        return True

    except Exception as e:
        logger.error(f"❌ TESTE 2: FALHOU - {e}\n")
        return False


async def test_integration():
    """Teste de integração completo"""

    logger.info("=" * 60)
    logger.info("🧪 TESTE 3: INTEGRAÇÃO COMPLETA")
    logger.info("=" * 60)

    analyzer = PatternAnalyzer()

    # Simular sessão real
    logger.info("\n📊 Simulando sessão de jogo...")

    session_results = [
        'BANKER', 'BANKER', 'BANKER', 'BANKER',  # Streak
        'PLAYER',  # Reversão
        'BANKER', 'PLAYER', 'BANKER', 'PLAYER',  # ZigZag
        'BANKER', 'BANKER',  # Double início
        'PLAYER', 'PLAYER',  # Double
    ]

    for i, outcome in enumerate(session_results, 1):
        result = GameResult(
            outcome=outcome,
            timestamp=datetime.now(),
            table_id='INTEGRATION_TEST',
            round_number=i
        )

        analyzer.add_result(result)

        # Verificar sinais
        signal = analyzer.get_best_signal(min_confidence=65)

        if signal:
            logger.info(f"🎯 Rodada {i}: {outcome} → SINAL: {signal.type} ({signal.prediction} {signal.confidence:.1f}%)")

    stats = analyzer.get_stats_summary()
    logger.info(f"\n📊 Estatísticas finais:")
    logger.info(f"   Total: {stats['total_rounds']} rodadas")
    logger.info(f"   Player: {stats['player_wins']} ({stats['player_ratio']}%)")
    logger.info(f"   Banker: {stats['banker_wins']} ({stats['banker_ratio']}%)")
    logger.info(f"   Últimos 10: {stats['last_10']}")

    logger.info("\n✅ TESTE 3: APROVADO\n")
    return True


async def run_all_tests():
    """Executa todos os testes"""

    logger.info("\n" + "=" * 60)
    logger.info("🚀 INICIANDO TESTES DO SISTEMA BETANO ANALYZER")
    logger.info("=" * 60 + "\n")

    results = []

    # Teste 1: Analisador
    results.append(await test_analyzer())

    # Teste 2: Telegram (se configurado)
    import os
    from dotenv import load_dotenv

    load_dotenv()

    token = os.getenv('TELEGRAM_BOT_TOKEN')
    chat_id = os.getenv('TELEGRAM_CHAT_ID')

    results.append(await test_telegram(token, chat_id))

    # Teste 3: Integração
    results.append(await test_integration())

    # Resultado final
    logger.info("=" * 60)
    logger.info("📋 RESULTADO DOS TESTES")
    logger.info("=" * 60)

    if all(results):
        logger.info("\n✅ TODOS OS TESTES PASSARAM!")
        logger.info("\n🎉 Sistema pronto para uso!")
        logger.info("\n📝 Próximos passos:")
        logger.info("   1. Execute: python main.py")
        logger.info("   2. Digite os resultados das rodadas")
        logger.info("   3. Receba sinais no Telegram")
        return 0
    else:
        logger.error("\n❌ ALGUNS TESTES FALHARAM")
        logger.error("\n🔧 Corrija os erros antes de usar o sistema")
        return 1


if __name__ == "__main__":
    exit_code = asyncio.run(run_all_tests())
    sys.exit(exit_code)
