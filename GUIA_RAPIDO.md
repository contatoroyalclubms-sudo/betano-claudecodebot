# 🚀 GUIA RÁPIDO - 5 MINUTOS PARA COMEÇAR

## ✅ CHECKLIST DE SETUP

### 1️⃣ INSTALAR (5 min)

```bash
# Terminal/CMD
cd "C:\Users\User\OneDrive\Desktop\batano jogo\betano_analyzer"

# Instalar dependências
pip install -r requirements.txt

# Instalar navegador
playwright install chromium
```

### 2️⃣ CONFIGURAR TELEGRAM (2 min)

**Passo 1**: Criar Bot
- Abra Telegram
- Procure: `@BotFather`
- Envie: `/newbot`
- Siga as instruções
- **COPIE O TOKEN**

**Passo 2**: Pegar Chat ID
- Envie mensagem para seu bot (qualquer coisa)
- Abra: `https://api.telegram.org/bot<SEU_TOKEN>/getUpdates`
- Procure: `"chat":{"id": 123456789}`
- **COPIE O ID**

**Passo 3**: Configurar `.env`
```bash
# Copiar arquivo exemplo
cp .env.example .env

# Editar .env (Bloco de Notas)
TELEGRAM_BOT_TOKEN=seu_token_aqui
TELEGRAM_CHAT_ID=seu_chat_id_aqui
```

### 3️⃣ EXECUTAR (1 min)

```bash
python main.py
```

## 🎮 COMO USAR

### Modo Manual (Atual)

1. **Execute o sistema**
   ```bash
   python main.py
   ```

2. **Abra Betano em outro navegador**
   - https://www.betano.bet.br/casino/live/games/baccarat-a/1474/tables/

3. **Digite resultados no terminal**
   ```
   Rodada 1: P (Player venceu)
   Rodada 2: B (Banker venceu)
   Rodada 3: P
   ...
   ```

4. **Receba sinais no Telegram** 📱
   - Quando padrão for detectado
   - Confiança ≥ 65%

## 💡 INTERPRETAR SINAIS

### Sinal Exemplo:

```
🎯 SINAL BACARAT

🔴 ENTRADA: BANKER

📊 ANÁLISE
├─ Padrão: STREAK_REVERSAL
├─ Confiança: 75.0%
├─ Nível: ALTA

🔍 DETALHES
├─ Streak Length: 4
├─ Streak Side: PLAYER
├─ Last 10: PPPPBBPBPB

💡 RECOMENDAÇÃO
├─ Stake: 2-3% da banca
├─ Stop: Após 2 perdas
└─ Take Profit: +30%
```

**Como ler:**
- **ENTRADA**: Onde apostar (PLAYER ou BANKER)
- **Confiança**: Quanto confiar no sinal
  - 75%+ = ALTA (stake 2-3%)
  - 65-75% = MÉDIA (stake 1-2%)
- **Padrão**: Qual padrão foi detectado
- **Detalhes**: Informações técnicas

## 💰 GESTÃO DE BANCA RÁPIDA

| Confiança | Stake      | Exemplo (Banca R$100) |
|-----------|------------|------------------------|
| 75%+      | 2-3%       | R$ 2,00 - R$ 3,00      |
| 65-75%    | 1-2%       | R$ 1,00 - R$ 2,00      |
| <65%      | NÃO APOSTE | R$ 0,00                |

**Regras:**
- ✅ Stop após 2 perdas seguidas
- ✅ Stop diário: -10%
- ✅ Take profit: +30%
- ❌ NUNCA aumentar aposta após perda

## 🎯 PADRÕES PRINCIPAIS

### 1. STREAK (Sequência)
```
PPPP → Sinal BANKER (reversão)
BBBB → Sinal PLAYER (reversão)
```

### 2. ZIGZAG (Alternância)
```
PBPBPB → Sinal PLAYER (continua alternando)
BPBPBP → Sinal BANKER (continua alternando)
```

### 3. DOUBLE
```
PPBBPP → Sinal BANKER (novo double)
BBPPBB → Sinal PLAYER (novo double)
```

## 🐛 PROBLEMAS COMUNS

**❌ Bot não envia mensagem**
```bash
# Verificar:
1. Token correto no .env?
2. Enviou mensagem para o bot primeiro?
3. Chat ID correto?
```

**❌ Erro ao instalar**
```bash
# Tentar:
python -m pip install --upgrade pip
pip install -r requirements.txt --upgrade
```

**❌ Playwright não funciona**
```bash
playwright install chromium --force
```

## 📊 EXEMPLO DE SESSÃO

```
13:00 - Início
Banca: R$ 100,00

13:15 - Sinal 1: BANKER (75%)
Aposta: R$ 2,00 → GANHOU
Banca: R$ 103,90

13:30 - Sinal 2: PLAYER (70%)
Aposta: R$ 2,00 → PERDEU
Banca: R$ 101,90

13:45 - Sinal 3: BANKER (78%)
Aposta: R$ 2,00 → GANHOU
Banca: R$ 105,80

14:00 - Stop (+5.8%)
Lucro: R$ 5,80 ✅
```

## ⚡ COMANDOS TELEGRAM

```
/start  - Iniciar bot
/stats  - Ver estatísticas
/help   - Ajuda completa
```

## 🎯 OBJETIVO

**LUCRO CONSISTENTE** através de:
- Padrões estatísticos comprovados
- Gestão rigorosa de risco
- Sinais de alta confiança
- Disciplina total

## 📝 NOTAS IMPORTANTES

1. **Sempre comece com entrada manual** para entender o sistema
2. **Anote seus resultados** para acompanhar performance
3. **Siga RIGOROSAMENTE** a gestão de banca
4. **Não opere com emoção** - confie no sistema
5. **Pare quando atingir meta** diária

---

**SUCESSO! 🎯**

Agora execute `python main.py` e comece a receber sinais!
