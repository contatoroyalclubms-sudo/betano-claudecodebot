# 🤖 BOT AUTOMÁTICO BETANO BACARAT

Sistema completo de análise automática de padrões com bot Telegram integrado.

---

## 🚀 INÍCIO RÁPIDO (3 PASSOS)

### 1️⃣ Instalar
```bash
# Windows
setup.bat

# Ou manualmente:
pip install -r requirements.txt
playwright install chromium
```

### 2️⃣ Configurar
```bash
# Copiar .env
cp .env.example .env

# Editar (Bloco de Notas)
notepad .env
```

**Preencha:**
```env
BETANO_EMAIL=seu_email@gmail.com
BETANO_PASSWORD=sua_senha
TELEGRAM_BOT_TOKEN=token_do_botfather
TELEGRAM_CHAT_ID=seu_chat_id
```

### 3️⃣ Executar
```bash
python bot_automatico.py
```

**Escolha:**
- `1` = 🤖 Modo Automático (experimental)
- `2` = 🎮 Modo Manual (recomendado - **FUNCIONA 100%**)

---

## 🎮 MODO MANUAL (RECOMENDADO)

### Como Funciona:
1. Você abre Betano em outro navegador
2. Faz login manualmente
3. Entra em uma mesa de Bacarat
4. Digite os resultados no bot: `P` (Player), `B` (Banker), `T` (Tie)
5. Bot analisa e envia sinais automaticamente! 🎯

### Exemplo:
```
Rodada 1 - Resultado (P/B/T): P
Rodada 2 - Resultado (P/B/T): P
Rodada 3 - Resultado (P/B/T): P
Rodada 4 - Resultado (P/B/T): P

🎯 SINAL DETECTADO!
   Tipo: STREAK_REVERSAL
   Predição: BANKER
   Confiança: 70%

📱 Enviado para Telegram!
```

---

## 🤖 MODO AUTOMÁTICO (EXPERIMENTAL)

### Como Funciona:
1. Bot faz login sozinho
2. Navega para mesa
3. Tenta capturar resultados automaticamente
4. Analisa e envia sinais

### Status:
- ✅ Login automático: **FUNCIONA**
- ✅ Navegação: **FUNCIONA**
- ⚠️ Captura automática: **EM DESENVOLVIMENTO**

**Nota:** Pode não capturar 100% dos resultados ainda.

---

## 📊 PADRÕES DETECTADOS

### 1. STREAK_REVERSAL
- **Quando**: 4+ resultados iguais (ex: PPPP)
- **Sinal**: Aposta no oposto (BANKER)
- **Confiança**: 60-85%

### 2. ZIGZAG
- **Quando**: Alternância P-B-P-B
- **Sinal**: Continua alternando
- **Confiança**: 55-75%

### 3. DOUBLE PATTERN
- **Quando**: PP-BB-PP
- **Sinal**: Novo double
- **Confiança**: 68%

### 4. STATISTICAL_REBALANCE
- **Quando**: >65% um lado
- **Sinal**: Aposta no outro
- **Confiança**: 55-70%

---

## 📱 TELEGRAM - SETUP RÁPIDO

### 1. Criar Bot:
1. Telegram → `@BotFather`
2. `/newbot`
3. Copie o **TOKEN**

### 2. Descobrir Chat ID:
1. Envie mensagem pro bot
2. Abra: `https://api.telegram.org/bot<TOKEN>/getUpdates`
3. Procure: `"chat":{"id": 123456789}`

### 3. Configurar:
```env
TELEGRAM_BOT_TOKEN=seu_token
TELEGRAM_CHAT_ID=123456789
```

✅ Pronto! Receberá sinais automaticamente!

---

## 💰 GESTÃO DE BANCA AUTOMÁTICA

| Confiança | Stake | Ação |
|-----------|-------|------|
| **75%+** | 2-3% | ✅ Apostar |
| **65-75%** | 1-2% | ✅ Apostar |
| **<65%** | 0% | ❌ Não apostar |

### Proteções:
- ✅ Stop: 2 perdas seguidas
- ✅ Stop diário: -10%
- ✅ Take profit: +30%

---

## 📂 ESTRUTURA DO PROJETO

```
betano_analyzer/
├── bot_automatico.py         # 🤖 BOT PRINCIPAL
├── main.py                   # Sistema original
├── test_system.py            # Testes
│
├── core/
│   ├── scraper.py           # Web scraping
│   ├── analyzer.py          # Análise de padrões
│   └── telegram_bot.py      # Bot Telegram
│
├── data/
│   └── signals.json         # Sinais enviados
│
├── logs/
│   └── bot_automatico.log   # Logs
│
└── docs/
    ├── README_BOT.md        # Este arquivo
    ├── GUIA_BOT_AUTOMATICO.md  # Guia completo
    ├── DESCOBERTAS.md       # Análise técnica
    └── GUIA_RAPIDO.md       # Setup rápido
```

---

## 🔧 COMANDOS ÚTEIS

```bash
# Executar bot
python bot_automatico.py

# Modo manual antigo
python main.py

# Testes
python test_system.py

# Ver logs
cat logs/bot_automatico.log

# Ver sinais
cat data/signals.json
```

---

## 🐛 PROBLEMAS COMUNS

### "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### "Credenciais não configuradas"
```bash
# Editar .env
notepad .env
```

### "Telegram não recebe"
```bash
# 1. Confirme token e chat_id
# 2. Envie mensagem pro bot primeiro
# 3. Verifique .env
```

### "Bot não detecta padrões"
```
# Precisa de pelo menos 10 resultados
# Continue digitando...
```

---

## 📖 DOCUMENTAÇÃO COMPLETA

- **GUIA_BOT_AUTOMATICO.md** - Tutorial detalhado
- **DESCOBERTAS.md** - Engenharia reversa
- **GUIA_RAPIDO.md** - Setup em 5 minutos
- **COMPARACAO.md** - Análise técnica

---

## ✅ FEATURES

### Implementadas:
- ✅ Modo manual 100% funcional
- ✅ Login automático
- ✅ Análise de 4 padrões
- ✅ Bot Telegram
- ✅ Gestão de banca
- ✅ Logs completos
- ✅ Estatísticas em tempo real

### Em Desenvolvimento:
- ⏳ Captura automática WebSocket
- ⏳ OCR para canvas
- ⏳ Multi-mesa
- ⏳ Dashboard web
- ⏳ Backtesting

---

## 🎯 RECOMENDAÇÕES

### ✅ FAZER:
1. Começar com **modo manual**
2. Anotar resultados
3. Seguir gestão de banca
4. Respeitar stops

### ❌ NÃO FAZER:
1. Perseguir perdas
2. Aumentar stake após perda
3. Ignorar sinais
4. Operar com emoção

---

## 📊 EXEMPLO DE SESSÃO

```
$ python bot_automatico.py

🤖 BETANO BACARAT BOT
===================================
Escolha o modo:
  1. 🤖 AUTOMÁTICO
  2. 🎮 MANUAL

Digite 1 ou 2: 2

🎮 MODO MANUAL - Digite resultados
===================================

Rodada 1 - Resultado (P/B/T): B
Rodada 2 - Resultado (P/B/T): B
Rodada 3 - Resultado (P/B/T): B
Rodada 4 - Resultado (P/B/T): B

🎯🎯🎯 SINAL! 🎯🎯🎯
Predição: PLAYER
Confiança: 70%

📱 Telegram: Sinal enviado!

Rodada 5 - Resultado (P/B/T): P
✅ ACERTOU! 🎉
```

---

## 📞 SUPORTE

### Problemas?
1. Leia `GUIA_BOT_AUTOMATICO.md`
2. Verifique logs em `logs/`
3. Teste no modo manual primeiro

### Logs Importantes:
```bash
# Logs do bot
tail -f logs/bot_automatico.log

# Sinais enviados
cat data/signals.json | jq
```

---

## ⚠️ AVISOS

- ✅ Use para fins educacionais
- ✅ Sempre com gestão de risco
- ✅ Nunca aposte mais que pode perder
- ✅ Respeite termos de serviço

---

## 🎉 COMEÇAR AGORA

```bash
# 1. Instalar
pip install -r requirements.txt
playwright install chromium

# 2. Configurar
cp .env.example .env
notepad .env  # Preencher credenciais

# 3. Executar
python bot_automatico.py

# 4. Escolher modo 2 (Manual)

# 5. Digitar resultados

# 6. Receber sinais! 🎯
```

---

**🚀 BOA SORTE E BOAS ANÁLISES! 🚀**

*Sistema criado com foco em RESULTADOS, não em complexidade!*
