# 🔐 GUIA COMPLETO - LOGIN OAUTH GOOGLE SEGURO

## 🎯 VISÃO GERAL

Este sistema implementa login **OAuth Google** para a Betano, que é:

- ✅ **Mais Seguro**: Nenhuma senha armazenada no código
- ✅ **Suporta 2FA**: Autenticação de dois fatores do Google
- ✅ **Sessão Persistente**: Login único, reutilização automática
- ✅ **Método Oficial**: Padrão OAuth do Google

## 🛠️ INSTALAÇÃO E CONFIGURAÇÃO

### PASSO 1: CONFIGURAR OAUTH GOOGLE

```bash
cd "C:\Users\User\OneDrive\Desktop\batano jogo\betano_analyzer"
python google_login_setup.py
```

**O que acontece:**

1. 🌐 Abre navegador com perfil persistente
2. 🔐 Pede para fazer login no Google (VOCÊ digita a senha)
3. 🎰 Acessa Betano e faz login via OAuth
4. 💾 Salva sessão para reutilização automática
5. ✅ Configura arquivo .env automaticamente

### PASSO 2: EXECUTAR SISTEMA

```bash
python main_oauth.py
```

## 📋 PROCESSO DETALHADO

### CONFIGURAÇÃO INICIAL (ÚNICA VEZ):

1. **Execute o configurador:**

   ```bash
   python google_login_setup.py
   ```

2. **Siga as instruções na tela:**

   - ✅ Navegador abre automaticamente
   - ✅ Sistema preenche email: `Contato.royalclubms@gmail.com`
   - 🔐 **VOCÊ digita a senha manualmente**
   - 📱 Complete 2FA se solicitado
   - 🎰 Sistema acessa Betano via OAuth
   - ✅ Sessão é salva automaticamente

3. **Configuração concluída!**
   - ✅ Arquivo `.env` atualizado
   - ✅ Pasta `browser_data/` criada (sessão persistente)
   - ✅ Arquivo `session_data.json` criado

### EXECUÇÃO NORMAL (AUTOMÁTICA):

```bash
python main_oauth.py
```

**O sistema:**

- 🔄 Carrega sessão OAuth salva
- 🎰 Acessa Betano automaticamente (já logado)
- 📊 Monitora mesas de Baccarat
- 🎯 Detecta padrões e envia alertas

## 🔧 ARQUIVOS CRIADOS

### `.env` (configurações)

```properties
LOGIN_METHOD=google_oauth
GOOGLE_EMAIL=Contato.royalclubms@gmail.com
USE_PERSISTENT_SESSION=true
BROWSER_DATA_DIR=browser_data
BETANO_URL=https://br.betano.com
TEST_MODE=true
CONFIDENCE_THRESHOLD=0.95
```

### `browser_data/` (pasta)

- Contém perfil do navegador com login salvo
- **NÃO compartilhe esta pasta** (contém sua sessão)

### `session_data.json` (dados da sessão)

```json
{
  "timestamp": "2025-10-06T22:30:00",
  "google_email": "Contato.royalclubms@gmail.com",
  "login_method": "google_oauth",
  "browser_data_path": "browser_data"
}
```

## 🚀 COMANDOS PRINCIPAIS

### Configurar OAuth (primeira vez):

```bash
python google_login_setup.py
```

### Executar sistema:

```bash
python main_oauth.py
```

### Reconfigurar (se sessão expirar):

```bash
python google_login_setup.py
```

## 📱 CONFIGURAÇÃO TELEGRAM (OPCIONAL)

Edite o `.env` para receber alertas:

```properties
TELEGRAM_BOT_TOKEN=seu_token_aqui
TELEGRAM_CHAT_ID=seu_chat_id_aqui
```

**Como conseguir:**

1. Telegram → @BotFather → `/newbot`
2. Copie o token
3. Envie mensagem para seu bot
4. Acesse: `https://api.telegram.org/bot<TOKEN>/getUpdates`
5. Copie o chat_id

## ⚡ RESOLUÇÃO DE PROBLEMAS

### "OAuth não configurado"

```bash
# Execute a configuração inicial
python google_login_setup.py
```

### "Sessão OAuth expirada"

```bash
# Reconfigure (Google expira sessões periodicamente)
python google_login_setup.py
```

### "Erro de dependências"

```bash
# Reinstale as bibliotecas
pip install -r requirements.txt
playwright install chromium
```

### "Erro de encoding/emojis"

```bash
# Use a versão OAuth que trata isso
python main_oauth.py
```

## 🔒 SEGURANÇA

### ✅ O QUE É SEGURO:

- ✅ Nenhuma senha no código fonte
- ✅ Login via OAuth padrão do Google
- ✅ Sessão local criptografada pelo navegador
- ✅ Suporte completo a 2FA

### ⚠️ PRECAUÇÕES:

- 🔐 **MUDE suas senhas após os testes**
- 🚫 **NÃO compartilhe** a pasta `browser_data/`
- 🔄 **Reconecte periodicamente** (sessões expiram)
- 📱 **Use 2FA** na conta Google

## 📊 FUNCIONALIDADES

### MONITORAMENTO:

- 🎰 **Acesso automático** à Betano via OAuth
- 📊 **Monitoramento em tempo real** das mesas
- 🎯 **Detecção de padrões** automatizada
- 📈 **Análise estatística** avançada

### PADRÕES DETECTADOS:

- 🔄 **Streak Reversal** (sequências P/B)
- ⚡ **ZigZag Patterns** (alternâncias)
- 📊 **Statistical Rebalance** (desbalanceamentos)
- 🎯 **Double Patterns** (padrões PP-BB)

### ALERTAS:

- 📱 **Telegram** (se configurado)
- 📋 **Logs detalhados** no terminal
- 🎯 **Apenas sinais confiáveis** (>95% confiança)

## 🎉 VANTAGENS OAUTH

Comparado ao método anterior:

| Aspecto    | Método Antigo       | **Método OAuth**        |
| ---------- | ------------------- | ----------------------- |
| Segurança  | ❌ Senhas no código | ✅ OAuth seguro         |
| 2FA        | ❌ Não suportado    | ✅ Totalmente suportado |
| Manutenção | ❌ Senha expira     | ✅ Renovação automática |
| Riscos     | ❌ Alto             | ✅ Mínimo               |
| Facilidade | ❌ Complexo         | ✅ Setup único          |

## 📞 SUPORTE

Se encontrar problemas:

1. **Verifique os logs** no terminal
2. **Execute novamente** o configurador OAuth
3. **Confirme** que sua conexão com internet está estável
4. **Teste manualmente** o acesso à Betano no navegador

---

## ⚡ EXECUÇÃO RÁPIDA

```bash
# Setup inicial (única vez)
python google_login_setup.py

# Executar sistema
python main_oauth.py
```

**🎯 Sistema pronto para uso com máxima segurança!**
