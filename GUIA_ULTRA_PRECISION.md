# 🎯 GUIA - BOT DE PRECISÃO MÁXIMA EVOLUTION GAMING

## 🎮 SOBRE O BOT

Este é o **BOT DE PRECISÃO MÁXIMA** específico para **Baccarat A Evolution Gaming** na Betano.

### ✨ Diferenciais:

1. **100% CONFLUÊNCIA** - Só sinaliza quando TODOS os 5 gráficos concordam
2. **ESPECÍFICO EVOLUTION** - Otimizado para interface Evolution Gaming
3. **SEM MARTINGALE** - Apostas fixas sempre
4. **SEM AUTOMAÇÃO DE APOSTAS** - Você decide e aposta manualmente
5. **ANÁLISE DOS 5 ROADS** - Main, Bead Plate, Big Eye, Small, Cockroach
6. **10 PADRÕES EVOLUTION** - Detecta padrões específicos do Evolution

---

## 📦 COMPONENTES DO SISTEMA

### 1. `evolution_baccarat_analyzer.py`
- Analisador específico para Evolution Gaming
- Captura os 5 gráficos (roads)
- Detecção de cores via OpenCV
- Screenshot otimizado

### 2. `confluence_system.py`
- Sistema de confluência 100%
- Verifica se TODOS os gráficos concordam
- Rastreamento de acertos
- Relatórios detalhados

### 3. `evolution_patterns.py`
- 10 padrões específicos Evolution:
  - Dragon Tail (7+ consecutivos)
  - Double Dragon
  - Ping Pong (alternância perfeita)
  - Strong Streak (4-6 consecutivos)
  - Perfect Zigzag
  - Triple Pattern
  - Break Point
  - Trend Reversal
  - Balance Point
  - Momentum Shift

### 4. `ultra_precision_bot.py`
- Bot principal
- Orquestra todos os componentes
- Loop de análise contínua
- Telegram integrado

---

## ⚙️ INSTALAÇÃO E CONFIGURAÇÃO

### Passo 1: Instalar Dependências

```bash
# Navegar para pasta
cd "C:\Users\User\OneDrive\Desktop\batano jogo\betano_analyzer"

# Instalar (se ainda não instalou)
pip install -r requirements.txt

# Instalar OpenCV (para análise de imagens)
pip install opencv-python pillow numpy

# Instalar Playwright
playwright install chromium
```

### Passo 2: Configurar Credenciais

```bash
# Editar .env
notepad .env
```

**Adicionar/verificar:**
```env
# Betano
BETANO_EMAIL=seu_email@gmail.com
BETANO_PASSWORD=sua_senha

# Telegram (OBRIGATÓRIO para receber sinais)
TELEGRAM_BOT_TOKEN=seu_token_aqui
TELEGRAM_CHAT_ID=seu_chat_id_aqui
```

### Passo 3: Criar Pastas Necessárias

```bash
# Criar diretórios
mkdir data\ultra_precision
mkdir data\evolution_screenshots
mkdir logs
```

---

## 🚀 EXECUÇÃO

### Modo 1: Executar Bot Completo

```bash
python ultra_precision_bot.py
```

**O que acontece:**
1. ✅ Abre navegador (não-headless)
2. ✅ Faz login na Betano
3. ✅ Navega para Baccarat A Evolution
4. ✅ Aguarda jogo carregar
5. ✅ Inicia análise contínua
6. ✅ A cada ~40s captura e analisa os 5 gráficos
7. ✅ Envia sinal no Telegram quando há 100% confluência

### Modo 2: Testar Componentes Individualmente

**Testar Evolution Analyzer:**
```bash
python evolution_baccarat_analyzer.py
```

**Testar Sistema de Confluência:**
```bash
python confluence_system.py
```

**Testar Detector de Padrões:**
```bash
python evolution_patterns.py
```

---

## 📊 COMO O BOT FUNCIONA

### Ciclo de Análise (a cada 40 segundos):

```
1. 📸 CAPTURA
   └─ Screenshot dos 5 gráficos Evolution

2. 🔍 ANÁLISE INDIVIDUAL
   ├─ Main Road → Detecta sequências e padrões
   ├─ Bead Plate → Analisa tendências
   ├─ Big Eye Road → Verifica padrão continua/quebra
   ├─ Small Road → Verifica padrão continua/quebra
   └─ Cockroach Road → Verifica padrão continua/quebra

3. 🎯 DETECÇÃO DE PADRÕES EVOLUTION
   ├─ Dragon Tail (7+ consecutivos)
   ├─ Ping Pong (alternância)
   ├─ Strong Streak (4-6)
   ├─ Trend Reversal
   └─ + 6 outros padrões

4. ✅ VERIFICAÇÃO DE CONFLUÊNCIA
   └─ TODOS os 5 gráficos concordam?
       ├─ SIM → ENVIAR SINAL! 🎉
       └─ NÃO → Aguardar próxima rodada ⏳

5. 📱 NOTIFICAÇÃO TELEGRAM
   └─ Sinal detalhado com:
       ├─ Entrada (BANKER ou PLAYER)
       ├─ Confiança
       ├─ Status dos 5 gráficos
       └─ Padrões Evolution detectados
```

---

## 🎯 ENTENDENDO A CONFLUÊNCIA

### O Que é Confluência 100%?

**Confluência** significa que TODOS os 5 gráficos Evolution apontam para a **MESMA direção**.

### Exemplo de CONFLUÊNCIA PERFEITA:

```
✅ Main Road     → BANKER (75%)
✅ Bead Plate    → BANKER (70%)
✅ Big Eye Road  → BANKER (72%)
✅ Small Road    → BANKER (68%)
✅ Cockroach     → BANKER (75%)

🎯 RESULTADO: SINAL BANKER COM CONFLUÊNCIA 100%!
```

### Exemplo SEM Confluência:

```
✅ Main Road     → BANKER (75%)
✅ Bead Plate    → BANKER (70%)
❌ Big Eye Road  → PLAYER (72%)
✅ Small Road    → BANKER (68%)
❌ Cockroach     → PLAYER (75%)

⏳ RESULTADO: AGUARDAR - Divergência detectada
```

**Motivo:** 3 gráficos dizem BANKER, 2 dizem PLAYER = SEM UNANIMIDADE

---

## 📱 SINAIS NO TELEGRAM

### Formato do Sinal:

```
🎯🔥 SINAL DE PRECISÃO MÁXIMA 🔥🎯

ENTRADA: BANKER

Confiança: 72.0%
Força: MÁXIMA

📊 CONFLUÊNCIA DOS 5 GRÁFICOS:

✅ MAIN_ROAD: BANKER (75%)
✅ BEAD_PLATE: BANKER (70%)
✅ BIG_EYE: BANKER (72%)
✅ SMALL_ROAD: BANKER (68%)
✅ COCKROACH: BANKER (75%)

🎯 PADRÕES EVOLUTION DETECTADOS:
✅ DRAGON_TAIL (85%)
✅ STRONG_STREAK (70%)

💰 RECOMENDAÇÃO:
Apostar R$ 10.00 em BANKER

📈 SESSÃO:
Sinais enviados: 3
Taxa de acerto: 66.7%

⏰ 18:45:32

⚠️ VOCÊ DECIDE SE APOSTA!
```

---

## 💰 GESTÃO DE BANCA

### Configuração Padrão:

```python
'betting_strategy': 'FLAT',  # Aposta fixa
'bet_amount': 10.00,         # R$ 10 por sinal
```

### Recomendações:

| Banca | Aposta Fixa | % |
|-------|-------------|---|
| R$ 500 | R$ 5-10 | 1-2% |
| R$ 1.000 | R$ 10-20 | 1-2% |
| R$ 2.000 | R$ 20-40 | 1-2% |

**NUNCA usar Martingale!** O bot usa apostas fixas sempre.

---

## 📊 OS 5 GRÁFICOS EVOLUTION

### 1. Main Road (Estrada Principal)
- **O que mostra:** Sequência de resultados
- **Cores:** Vermelho = Banker, Azul = Player
- **Uso:** Detecta streaks, dragons, zigzags

### 2. Bead Plate (Prato de Contas)
- **O que mostra:** Grid 6x6 com resultados
- **Cores:** Vermelho = Banker, Azul = Player, Verde = Tie
- **Uso:** Análise de tendências gerais

### 3. Big Eye Road
- **O que mostra:** Se padrão está organizado ou caótico
- **Cores:** Vermelho = padrão, Azul = caos
- **Uso:** Prever continuidade/quebra de padrão

### 4. Small Road
- **O que mostra:** Similar ao Big Eye, com lag diferente
- **Cores:** Vermelho = padrão, Azul = caos
- **Uso:** Confirmação de padrão

### 5. Cockroach Road (Cockroach Pig)
- **O que mostra:** Similar ao Small Road, lag maior
- **Cores:** Vermelho = padrão, Azul = caos
- **Uso:** Confirmação final de padrão

---

## 🎯 OS 10 PADRÕES EVOLUTION

### 1. Dragon Tail
- **Quando:** 7+ consecutivos iguais
- **Sinal:** Reverter para oposto
- **Confiança:** 75-95%

### 2. Double Dragon
- **Quando:** 2 dragons do mesmo lado seguidos
- **Sinal:** Reverter para oposto
- **Confiança:** 82%

### 3. Ping Pong
- **Quando:** 6+ alternâncias perfeitas
- **Sinal:** Continuar alternando
- **Confiança:** 72%

### 4. Strong Streak
- **Quando:** 4-6 consecutivos
- **Sinal:** Reverter
- **Confiança:** 60-70%

### 5. Perfect Zigzag
- **Quando:** 8+ alternâncias 100% perfeitas
- **Sinal:** Continuar alternando
- **Confiança:** 78%

### 6. Triple Pattern
- **Quando:** XXX-YYY-XXX (trincas)
- **Sinal:** Próximo oposto
- **Confiança:** 70%

### 7. Break Point
- **Quando:** Um lado domina 70%+
- **Sinal:** Quebra para outro lado
- **Confiança:** 68%

### 8. Trend Reversal
- **Quando:** Tendência muda claramente
- **Sinal:** Seguir nova tendência
- **Confiança:** 65%

### 9. Balance Point
- **Quando:** Muito equilibrado (diferença ≤10%)
- **Sinal:** Desbalancear para lado menor
- **Confiança:** 62%

### 10. Momentum Shift
- **Quando:** Momentum muda nas últimas 5 rodadas
- **Sinal:** Seguir novo momentum
- **Confiança:** 67%

---

## 📈 ESTATÍSTICAS E RELATÓRIOS

### Durante a Sessão:

```
╔════════════════════════════════════════╗
║  📊 ESTATÍSTICAS DA SESSÃO             ║
╠════════════════════════════════════════╣
║  Análises:                          25 ║
║  Sinais com confluência:             3 ║
║  Taxa confluência:               12.0% ║
║  Sinais corretos:                    2 ║
║  Taxa de acerto:                 66.7% ║
╠════════════════════════════════════════╣
║  💰 Banca: R$                  1020.00 ║
║  Lucro: R$                       +20.00 ║
╚════════════════════════════════════════╝
```

### Relatório Final:

Salvo em `data/ultra_precision/relatorio_YYYYMMDD_HHMMSS.txt`

---

## ⚙️ CONFIGURAÇÕES AVANÇADAS

### Editar `ultra_precision_bot.py`:

```python
self.config = {
    'mode': 'ULTRA_PRECISION',
    'min_confluence': 1.0,        # 100% = TODOS devem concordar
    'min_pattern_strength': 0.65, # 65% confiança mínima
    'bet_amount': 10.00,          # Valor aposta fixa
    'max_signals_per_session': 10,# Limite de sinais
    'min_data_points': 15         # Mínimo de dados
}
```

**Ajustar:**
- `bet_amount`: Valor que quer apostar (fixo)
- `max_signals_per_session`: Quantos sinais por sessão
- `min_pattern_strength`: Confiança mínima para aceitar padrão

---

## 🐛 TROUBLESHOOTING

### Problema: Bot não captura gráficos

**Solução:**
1. Verificar se está no Baccarat A Evolution (não outro jogo)
2. Ajustar coordenadas de captura em `evolution_baccarat_analyzer.py`
3. Verificar resolução da tela (ideal: 1920x1080)

### Problema: Não detecta padrões

**Solução:**
1. Aguardar pelo menos 15 rodadas
2. Verificar se Main Road tem dados
3. Checar logs: `logs/ultra_precision_bot.log`

### Problema: Telegram não recebe

**Solução:**
1. Verificar token e chat_id no .env
2. Enviar mensagem para o bot primeiro
3. Testar: `python -c "from core.telegram_bot import TelegramNotifier; import asyncio; bot = TelegramNotifier('TOKEN', 'CHAT_ID'); asyncio.run(bot.send_message('Teste'))"`

### Problema: "Dados insuficientes"

**Solução:**
- Aguardar mais rodadas (mínimo 15)
- Bot precisa construir histórico primeiro

---

## 📋 CHECKLIST PRÉ-USO

- [ ] Dependências instaladas (opencv-python, etc)
- [ ] .env configurado com credenciais
- [ ] Token e Chat ID Telegram corretos
- [ ] Pastas criadas (data, logs)
- [ ] Testou componentes individualmente
- [ ] Banca definida e aposta fixa configurada

---

## 🎯 FLUXO DE USO RECOMENDADO

### 1ª Sessão (Aprendizado):
```
1. Executar bot
2. Apenas OBSERVAR
3. Não apostar ainda
4. Anotar sinais enviados
5. Conferir se acertaram
6. Validar taxa de acerto > 60%
```

### 2ª Sessão (Teste com Pouco):
```
1. Apostar valores MÍNIMOS (R$ 2-5)
2. Seguir APENAS sinais com 100% confluência
3. Registrar todos resultados
4. Calcular lucro real
5. Validar estratégia funciona
```

### 3ª+ Sessão (Operacional):
```
1. Usar aposta fixa definida (1-2% banca)
2. Seguir sinais com confluência
3. Respeitar limite de sinais por dia
4. Parar ao atingir meta ou stop
5. Analisar relatórios
```

---

## ⚠️ AVISOS IMPORTANTES

### ✅ O QUE O BOT FAZ:
- Analisa os 5 gráficos Evolution
- Detecta padrões
- Verifica confluência
- Envia sinais no Telegram
- Registra estatísticas

### ❌ O QUE O BOT NÃO FAZ:
- NÃO aposta automaticamente
- NÃO usa Martingale
- NÃO garante 100% de acerto
- NÃO saca automaticamente
- NÃO gerencia sua banca sozinho

### 🎯 VOCÊ É RESPONSÁVEL POR:
- Decidir se aposta ou não
- Fazer a aposta manualmente
- Gerenciar sua banca
- Respeitar limites
- Parar quando necessário

---

## 📞 SUPORTE

### Logs:
```bash
# Ver logs em tempo real
tail -f logs/ultra_precision_bot.log

# Ver últimas 50 linhas
tail -n 50 logs/ultra_precision_bot.log
```

### Arquivos Importantes:
- `logs/ultra_precision_bot.log` - Log completo
- `data/ultra_precision/perfect_signals.json` - Sinais enviados
- `data/evolution_screenshots/` - Screenshots das análises
- `data/ultra_precision/relatorio_*.txt` - Relatórios

---

## 🎉 COMEÇAR AGORA!

```bash
# 1. Configurar
notepad .env

# 2. Executar
python ultra_precision_bot.py

# 3. Acompanhar sinais no Telegram

# 4. Apostar manualmente quando receber sinal

# 5. Registrar resultados

# 6. Lucrar com precisão! 🎯
```

---

**🎯 BOT DE PRECISÃO MÁXIMA - EVOLUTION GAMING 🎯**

*Confluência 100% | Sem Martingale | Controle Total*
