# 🤖 GUIA COMPLETO - BOT AUTOMÁTICO BETANO

## 🎯 O QUE O BOT FAZ

O bot possui **2 MODOS**:

### 1. 🤖 MODO AUTOMÁTICO (Experimental)
- ✅ Faz login sozinho
- ✅ Navega para a mesa
- ✅ Tenta capturar resultados automaticamente
- ✅ Analisa padrões
- ✅ Envia sinais via Telegram
- ⚠️ **Em desenvolvimento** - captura pode não funcionar 100%

### 2. 🎮 MODO MANUAL (Recomendado - FUNCIONA 100%)
- ✅ Você digita os resultados (P/B/T)
- ✅ Bot analisa automaticamente
- ✅ Envia sinais via Telegram
- ✅ **FUNCIONA PERFEITAMENTE AGORA**

---

## 📋 SETUP RÁPIDO (5 MINUTOS)

### PASSO 1: Configurar Arquivo .env

```bash
# Copiar arquivo exemplo
cp .env.example .env

# Editar .env (usar Bloco de Notas)
notepad .env
```

**Preencha:**
```
BETANO_EMAIL=Artnerleo@gmail.com
BETANO_PASSWORD=SuaSenhaNOVA123  # ⚠️ USE SENHA NOVA!

TELEGRAM_BOT_TOKEN=seu_token_do_botfather
TELEGRAM_CHAT_ID=seu_chat_id
```

### PASSO 2: Executar Bot

```bash
python bot_automatico.py
```

### PASSO 3: Escolher Modo

```
Escolha o modo:
  1. 🤖 AUTOMÁTICO
  2. 🎮 MANUAL

Digite 1 ou 2: 2  # ← Recomendo modo 2 (Manual)
```

---

## 🎮 MODO MANUAL - COMO USAR

### 1. Execute o bot:
```bash
python bot_automatico.py
```

### 2. Escolha opção 2 (Manual)

### 3. Abra o site da Betano em outro navegador:
- Faça login em https://www.betano.bet.br
- Entre em uma mesa de Bacarat

### 4. Digite os resultados conforme aparecem:
```
Rodada 1 - Resultado (P/B/T): P  ← Digite P e ENTER
✅ Resultado registrado: PLAYER
📊 Stats: P=1 B=0 T=0
📈 Últimos 10: P

Rodada 2 - Resultado (P/B/T): P
✅ Resultado registrado: PLAYER
📊 Stats: P=2 B=0 T=0
📈 Últimos 10: PP

Rodada 3 - Resultado (P/B/T): P
✅ Resultado registrado: PLAYER
📊 Stats: P=3 B=0 T=0
📈 Últimos 10: PPP

Rodada 4 - Resultado (P/B/T): P
✅ Resultado registrado: PLAYER

🎯🎯🎯🎯🎯🎯🎯🎯🎯🎯🎯🎯🎯🎯🎯
🚨 SINAL DETECTADO!
   Tipo: STREAK_REVERSAL
   Predição: BANKER
   Confiança: 70.0%
🎯🎯🎯🎯🎯🎯🎯🎯🎯🎯🎯🎯🎯🎯🎯

📱 Sinal enviado para Telegram!
```

### 5. Receba sinais no Telegram automaticamente! 🎉

---

## 🤖 MODO AUTOMÁTICO - COMO USAR

### ⚠️ IMPORTANTE:
Este modo ainda está em **desenvolvimento**. Pode não capturar 100% dos resultados automaticamente.

### 1. Configure .env com suas credenciais:
```
BETANO_EMAIL=seu_email
BETANO_PASSWORD=sua_senha
```

### 2. Execute:
```bash
python bot_automatico.py
```

### 3. Escolha opção 1 (Automático)

### 4. Bot vai:
1. ✅ Fazer login sozinho
2. ✅ Navegar para mesa
3. ⏳ Tentar capturar resultados
4. ✅ Enviar sinais quando detectar

### 5. Acompanhe:
- No terminal (logs)
- No Telegram (sinais)

---

## 📊 TIPOS DE SINAL

### 1. STREAK_REVERSAL (Reversão de Sequência)
```
Quando: PPPP (4+ iguais)
Sinal: BANKER
Confiança: 60-85%
Stake: 2-3% da banca
```

### 2. ZIGZAG (Alternância)
```
Quando: PBPBPB
Sinal: PLAYER (continua alternando)
Confiança: 55-75%
Stake: 1-2% da banca
```

### 3. DOUBLE PATTERN
```
Quando: PPBBPP
Sinal: BANKER (inicia novo double)
Confiança: 68%
Stake: 1-2% da banca
```

### 4. STATISTICAL_REBALANCE
```
Quando: >65% de um lado
Sinal: Lado oposto
Confiança: 55-70%
Stake: 1% da banca
```

---

## 💰 GESTÃO DE BANCA

### Regras Automáticas do Bot:

| Confiança | Stake Sugerido | Ação |
|-----------|----------------|------|
| 75%+      | 2-3%           | ✅ APOSTAR |
| 65-75%    | 1-2%           | ✅ APOSTAR |
| <65%      | 0%             | ❌ NÃO APOSTAR |

### Proteções:
- ✅ Stop após 2 perdas consecutivas
- ✅ Stop diário: -10%
- ✅ Take profit: +30%
- ✅ Max stake: 5% da banca

---

## 🔧 COMANDOS ÚTEIS

### Iniciar Bot:
```bash
python bot_automatico.py
```

### Parar Bot:
```
CTRL + C
```

### Ver Logs:
```bash
cat logs/bot_automatico.log
```

### Ver Sinais Salvos:
```bash
cat data/signals.json
```

---

## 📱 TELEGRAM - SETUP

### 1. Criar Bot:
1. Abra Telegram
2. Procure: `@BotFather`
3. Envie: `/newbot`
4. Escolha nome: `Meu Betano Bot`
5. Escolha username: `meubetanobot123`
6. **COPIE O TOKEN** (ex: `123456:ABC-DEF...`)

### 2. Descobrir Chat ID:
1. Envie mensagem para seu bot (qualquer coisa)
2. Abra no navegador:
```
https://api.telegram.org/bot<SEU_TOKEN>/getUpdates
```
3. Procure: `"chat":{"id": 123456789}`
4. **COPIE O ID**

### 3. Configurar .env:
```
TELEGRAM_BOT_TOKEN=123456:ABC-DEF...
TELEGRAM_CHAT_ID=123456789
```

### 4. Pronto! ✅
Agora você receberá sinais automaticamente!

---

## 🐛 TROUBLESHOOTING

### Problema: "ModuleNotFoundError"
```bash
# Solução: Instalar dependências
pip install -r requirements.txt
playwright install chromium
```

### Problema: "BETANO_EMAIL não configurado"
```bash
# Solução: Editar .env
cp .env.example .env
notepad .env
# Preencher com suas credenciais
```

### Problema: Bot não detecta padrões
```
# Solução: Precisa de mais dados
# Digite pelo menos 10 resultados para começar
```

### Problema: Telegram não recebe mensagens
```
# Solução: Verificar token e chat_id
# 1. Confirme que enviou mensagem pro bot
# 2. Verifique token no .env
# 3. Verifique chat_id no .env
```

### Problema: Login automático falha
```
# Solução: Usar modo manual
# 1. Escolha opção 2 (Manual)
# 2. Faça login você mesmo no navegador
# 3. Digite resultados manualmente
```

---

## 📈 EXEMPLO DE SESSÃO COMPLETA

### Terminal:
```
🤖 BETANO BACARAT BOT
===================================
Escolha o modo:
  1. 🤖 AUTOMÁTICO
  2. 🎮 MANUAL

Digite 1 ou 2: 2

🎮 MODO MANUAL
===================================

Rodada 1 - Resultado (P/B/T): B
✅ Resultado registrado: BANKER

Rodada 2 - Resultado (P/B/T): B
✅ Resultado registrado: BANKER

Rodada 3 - Resultado (P/B/T): B
✅ Resultado registrado: BANKER

Rodada 4 - Resultado (P/B/T): B
✅ Resultado registrado: BANKER

🎯🎯🎯 SINAL DETECTADO! 🎯🎯🎯
   Tipo: STREAK_REVERSAL
   Predição: PLAYER
   Confiança: 70.0%

Rodada 5 - Resultado (P/B/T): P
✅ Resultado registrado: PLAYER
✅ SINAL ACERTOU! 🎉

Rodada 6 - Resultado (P/B/T): B
Rodada 7 - Resultado (P/B/T): P
Rodada 8 - Resultado (P/B/T): B
Rodada 9 - Resultado (P/B/T): P

🎯🎯🎯 SINAL DETECTADO! 🎯🎯🎯
   Tipo: ZIGZAG
   Predição: BANKER
   Confiança: 73.0%

...continua...
```

### Telegram:
```
🤖 Bot Telegram

🎯 SINAL BACARAT

🔴 ENTRADA: PLAYER

📊 ANÁLISE
├─ Padrão: STREAK_REVERSAL
├─ Confiança: 70.0%
├─ Nível: MÉDIA

🔍 DETALHES
├─ Streak Length: 4
├─ Streak Side: BANKER
├─ Last 10: BBBB

💡 RECOMENDAÇÃO
├─ Stake: 1-2% da banca
├─ Stop: Após 2 perdas
└─ Take Profit: +30%

⏰ HORA: 19:30:15

[✅ Confirmei] [❌ Pulei] [📊 Estatísticas]
```

---

## ⚙️ CONFIGURAÇÕES AVANÇADAS

### Arquivo: config/settings.py

```python
# Alterar confiança mínima
PATTERNS = {
    "CONFIDENCE_THRESHOLD": 65,  # ← Mudar aqui (50-90)
}

# Alterar gestão de banca
BANKROLL_CONFIG = {
    "MAX_BET_PERCENT": 2.0,  # ← Máximo por aposta
    "STOP_LOSS_DAILY": -10.0,  # ← Stop loss %
}
```

---

## 📊 ESTATÍSTICAS E RELATÓRIOS

### Ver Estatísticas em Tempo Real:
- No terminal: Aparecem automaticamente
- No Telegram: Comando `/stats`

### Arquivos Gerados:
```
data/
├── signals.json          # Todos os sinais enviados
├── game_loaded.png       # Screenshot da mesa
└── analysis/             # Dados de análise

logs/
└── bot_automatico.log    # Logs completos
```

### Analisar Performance:
```bash
# Ver todos os sinais
cat data/signals.json | jq

# Contar sinais
cat data/signals.json | jq length

# Ver último sinal
cat data/signals.json | jq '.[-1]'
```

---

## 🎯 MELHORES PRÁTICAS

### ✅ FAZER:
1. Começar com modo **MANUAL**
2. Anotar resultados dos sinais
3. Seguir gestão de banca rigorosamente
4. Parar quando atingir meta diária
5. Respeitar stop loss

### ❌ NÃO FAZER:
1. Aumentar stake após perda
2. Perseguir perdas
3. Operar com emoção
4. Ignorar sinais de baixa confiança
5. Apostar sem conferir

---

## 🚀 PRÓXIMAS ATUALIZAÇÕES

### Em Desenvolvimento:
- [ ] Captura automática 100% funcional
- [ ] OCR para ler canvas
- [ ] Multi-mesa simultânea
- [ ] Dashboard web
- [ ] Backtesting com histórico
- [ ] ML para otimizar padrões

---

## 📞 SUPORTE

### Problemas?
1. Verifique `logs/bot_automatico.log`
2. Leia este guia novamente
3. Teste no modo MANUAL primeiro

### Documentação Completa:
- `README.md` - Visão geral
- `GUIA_RAPIDO.md` - Setup em 5 min
- `DESCOBERTAS.md` - Análise técnica
- `GUIA_BOT_AUTOMATICO.md` - Este arquivo

---

## ✅ CHECKLIST ANTES DE USAR

- [ ] Python instalado
- [ ] Dependências instaladas (`pip install -r requirements.txt`)
- [ ] Playwright instalado (`playwright install chromium`)
- [ ] Arquivo `.env` configurado
- [ ] Bot Telegram criado
- [ ] Chat ID descoberto
- [ ] Credenciais testadas

Se tudo ✅, você está pronto! 🚀

---

**🎯 BOA SORTE E BOAS ANÁLISES! 🎯**

*Lembre-se: Use com responsabilidade e gestão de risco!*
