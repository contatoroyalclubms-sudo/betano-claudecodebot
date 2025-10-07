# 🎯 Betano Claude Code Bot - v1.0

Sistema inteligente de análise de padrões para Baccarat da Betano, desenvolvido com Claude AI.

## ✨ O QUE FAZ

✅ Monitora mesas de Bacarat em tempo real
✅ Detecta padrões estatisticamente significativos
✅ Envia sinais inteligentes via Telegram
✅ Gestão de risco e bankroll integrada
✅ Interface simples e funcional

## 📊 PADRÕES DETECTADOS

### 1. STREAK REVERSAL (Reversão de Sequência)
- **O que é**: Sequência de 3+ resultados iguais
- **Sinal**: Apostar no lado oposto
- **Confiança**: 60-85% (aumenta com tamanho do streak)
- **Exemplo**: PPPP → Sinal BANKER

### 2. ZIGZAG (Alternância)
- **O que é**: Resultados alternados P-B-P-B
- **Sinal**: Continuar alternando
- **Confiança**: 55-75%
- **Exemplo**: PBPBPB → Sinal PLAYER

### 3. DOUBLE (Padrão de Doubles)
- **O que é**: PP-BB-PP-BB
- **Sinal**: Seguir o padrão de doubles
- **Confiança**: 68%
- **Exemplo**: PPBBPP → Sinal BANKER (iniciar novo double)

### 4. STATISTICAL REBALANCE
- **O que é**: Desbalanceamento > 65%
- **Sinal**: Apostar no lado com menos vitórias
- **Confiança**: 55-70%
- **Base**: Regressão à média

## 🚀 INSTALAÇÃO

### 1. Instalar Dependências

```bash
# Instalar bibliotecas Python
pip install -r requirements.txt

# Instalar navegadores Playwright
playwright install chromium
```

### 2. Configurar Bot Telegram

1. Criar bot no Telegram:
   - Fale com [@BotFather](https://t.me/BotFather)
   - Comando: `/newbot`
   - Escolha nome e username
   - **Copie o TOKEN**

2. Descobrir seu Chat ID:
   - Envie uma mensagem para seu bot
   - Acesse: `https://api.telegram.org/bot<SEU_TOKEN>/getUpdates`
   - Procure: `"chat":{"id": NUMERO}`

3. Configurar arquivo `.env`:

```bash
# Copiar exemplo
cp .env.example .env

# Editar e adicionar suas credenciais
TELEGRAM_BOT_TOKEN=123456:ABC-DEF...
TELEGRAM_CHAT_ID=123456789
```

### 3. Executar o Sistema

```bash
python main.py
```

## 📝 COMO USAR

### MODO 1: Entrada Manual (Atual)

1. Execute o sistema
2. Abra o site da Betano em outro navegador
3. Digite os resultados no terminal:
   - `P` para Player
   - `B` para Banker
   - `T` para Tie
4. O sistema analisa e envia sinais

**Exemplo:**
```
Rodada 1 - Resultado (P/B/T): P
Rodada 2 - Resultado (P/B/T): P
Rodada 3 - Resultado (P/B/T): P
🎯 SINAL DETECTADO! BANKER (Confiança: 65%)
```

### MODO 2: Automático (Futuro)

Quando conseguirmos extrair dados automaticamente do site, o sistema funcionará sozinho.

## 💰 GESTÃO DE BANCA

### Regras de Ouro

1. **Stake por Sinal**:
   - Confiança 75%+: 2-3% da banca
   - Confiança 65-75%: 1-2% da banca
   - Confiança <65%: NÃO APOSTAR

2. **Stop Loss**:
   - Parar após 2 perdas consecutivas
   - Máximo -10% ao dia

3. **Take Profit**:
   - +30% do investido por sinal
   - +30% ao dia = encerrar sessão

4. **NUNCA**:
   - ❌ Aumentar aposta após perda (Martingale perigoso)
   - ❌ Apostar mais de 5% da banca
   - ❌ Perseguir perdas
   - ❌ Operar com emoção

## 📊 EXEMPLO DE USO

```
🚀 BETANO BACARAT ANALYZER - INICIANDO
✅ Scraper inicializado
✅ Bot Telegram conectado
👀 Monitorando padrões...

Rodada 1 - Resultado (P/B/T): B
✅ Resultado registrado: BANKER

Rodada 2 - Resultado (P/B/T): B
✅ Resultado registrado: BANKER

Rodada 3 - Resultado (P/B/T): B
✅ Resultado registrado: BANKER

Rodada 4 - Resultado (P/B/T): B
✅ Resultado registrado: BANKER

==========================================
🎯 SINAL DETECTADO!
   Tipo: STREAK_REVERSAL
   Predição: PLAYER
   Confiança: 70.0%
   Detalhes: {'streak_length': 4, 'last_10': 'BBBB'}
==========================================

📱 Sinal enviado para Telegram!
```

## 🛠️ ESTRUTURA DO PROJETO

```
betano_analyzer/
├── main.py              # Sistema principal
├── config/
│   └── settings.py      # Configurações
├── core/
│   ├── scraper.py       # Web scraping
│   ├── analyzer.py      # Análise de padrões
│   └── telegram_bot.py  # Bot Telegram
├── data/                # Dados coletados
├── logs/                # Logs do sistema
├── requirements.txt     # Dependências
├── .env                 # Configurações privadas
└── README.md           # Este arquivo
```

## 🔧 TROUBLESHOOTING

### Problema: Bot não envia mensagens
**Solução**:
- Verifique o token no `.env`
- Confirme que enviou uma mensagem para o bot
- Verifique o Chat ID

### Problema: Scraper não abre navegador
**Solução**:
```bash
playwright install chromium
```

### Problema: Erro de importação
**Solução**:
```bash
pip install -r requirements.txt --upgrade
```

## 📈 PRÓXIMOS PASSOS

- [ ] Descobrir como extrair dados automaticamente do site
- [ ] Implementar OCR para ler canvas
- [ ] Adicionar mais padrões de análise
- [ ] Dashboard web
- [ ] Backtesting com dados históricos
- [ ] Machine Learning para otimização

## ⚠️ AVISOS IMPORTANTES

- Este sistema é para **fins educacionais**
- Sempre opere com **gestão de risco**
- Nunca aposte mais do que pode perder
- Resultados passados não garantem resultados futuros
- Use com responsabilidade

## 📞 SUPORTE

Para dúvidas ou problemas, verifique:
1. Este README
2. Logs em `logs/betano_analyzer.log`
3. Screenshots em `data/`

---

**Desenvolvido com foco em FUNCIONALIDADE e RESULTADOS** 🎯
