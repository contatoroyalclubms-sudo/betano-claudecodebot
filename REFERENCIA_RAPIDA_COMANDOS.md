# 📋 REFERÊNCIA RÁPIDA DE COMANDOS - BETANO ANALYZER

## ⚡ COMANDOS MAIS USADOS (COPY & PASTE)

### 🚀 **EXECUÇÃO IMEDIATA**

```bash
# Navegar e executar sistema principal
cd "C:\Users\User\OneDrive\Desktop\batano jogo\betano_analyzer" && python main_oauth.py

# Executar sistema alternativo
cd "C:\Users\User\OneDrive\Desktop\batano jogo\betano_analyzer" && python main_fixed.py

# Ultra precision (manual)
cd "C:\Users\User\OneDrive\Desktop\batano jogo\betano_analyzer" && python ultra_precision_bot.py
```

---

## 🔧 **SETUP E INSTALAÇÃO**

### **Setup Completo (Primeira Vez)**

```bash
cd "C:\Users\User\OneDrive\Desktop\batano jogo\betano_analyzer"
pip install -r requirements.txt
playwright install chromium
python google_login_setup.py
python main_oauth.py
```

### **Reinstalar Dependências**

```bash
pip install -r requirements.txt --force-reinstall
playwright install chromium
```

### **Verificar Instalação**

```bash
python test_dependencies.py
python check_system.py
```

---

## 🔐 **OAUTH E SEGURANÇA**

### **Configurar OAuth (Primeira Vez)**

```bash
python google_login_setup.py
```

### **Reconfigurar OAuth (Sessão Expirada)**

```bash
rmdir /s browser_data
del session_data.json
python google_login_setup.py
```

### **Testar Login Seguro**

```bash
python test_secure_login.py
```

---

## 🎯 **SISTEMAS DISPONÍVEIS**

### **1. Sistema Principal OAuth (Recomendado)**

```bash
python main_oauth.py
```

- ✅ Login automático via OAuth Google
- ✅ Máxima segurança (sem senhas no código)
- ✅ Suporte 2FA
- ✅ Monitoramento contínuo

### **2. Sistema Corrigido (Alternativo)**

```bash
python main_fixed.py
```

- ✅ Sem problemas de encoding
- ✅ Timeouts otimizados
- ✅ Funciona sem OAuth
- ⚠️ Menos seguro

### **3. Ultra Precision Bot (Manual)**

```bash
python ultra_precision_bot.py
```

- ✅ Apostas fixas R$ 25,00
- ✅ 100% confluência
- ✅ Controle manual total
- ✅ Máxima precisão

### **4. Bot Telegram Interativo**

```bash
python telegram_bot_interativo.py
```

- ✅ Controle via Telegram
- ✅ Comandos interativos
- ✅ Notificações push

### **5. Sistema Automático**

```bash
python bot_automatico.py
```

- ✅ Totalmente automático
- ⚠️ Requer credenciais

---

## 📊 **ANÁLISE E TESTES**

### **Análise de Padrões**

```bash
python analyze_betano.py        # Análise geral
python big_road_analyzer.py     # Big Road patterns
python evolution_patterns.py    # Evolution Gaming
python confluence_system.py     # Sistema confluência
python backtesting.py          # Backtesting histórico
```

### **Testes do Sistema**

```bash
python test_dependencies.py     # Testar dependências
python test_system.py          # Testar sistema completo
python run_all_tests.py        # Executar todos testes
python check_system.py         # Verificar sistema
```

---

## 🛠️ **MANUTENÇÃO E TROUBLESHOOTING**

### **Limpar Cache**

```bash
rmdir /s __pycache__
rmdir /s browser_data
del *.pyc
```

### **Ver Logs**

```bash
# Ver logs recentes
type logs\betano_analyzer.log

# Ver últimas 20 linhas
powershell "Get-Content 'logs\betano_analyzer.log' -Tail 20"

# Monitorar logs em tempo real
powershell "Get-Content 'logs\betano_analyzer.log' -Wait"
```

### **Backup de Configurações**

```bash
copy .env .env.backup
copy config\settings.py config\settings.backup
xcopy browser_data browser_backup\ /E /I
```

### **Restaurar Configurações**

```bash
copy .env.backup .env
copy config\settings.backup config\settings.py
```

---

## ⚙️ **CONFIGURAÇÕES RÁPIDAS**

### **Editar Configurações Principais**

```bash
notepad config\settings.py      # Configurações gerais
notepad .env                    # Variáveis ambiente
notepad ultra_precision_bot.py  # Bot precision
```

### **Ver Configurações Atuais**

```bash
type .env | findstr "TELEGRAM\|OAUTH\|BET"
type config\settings.py | findstr "BANKROLL\|BET"
```

### **Alterar Valores de Aposta**

```bash
# Ultra Precision (linha ~60)
# 'bet_amount': 50.00,  # Altere aqui

# Sistema Principal (config/settings.py ~40)
# "INITIAL": 5000.00,        # Banca inicial
# "MAX_BET_PERCENT": 2.0,    # % máximo
```

---

## 📱 **TELEGRAM**

### **Configurar Bot**

```bash
# 1. @BotFather no Telegram
# 2. /newbot
# 3. Copiar token
# 4. Editar .env:
TELEGRAM_BOT_TOKEN=seu_token_aqui
TELEGRAM_CHAT_ID=seu_chat_id_aqui
```

### **Descobrir Chat ID**

```bash
# 1. Envie mensagem para o bot
# 2. Acesse: https://api.telegram.org/botSEU_TOKEN/getUpdates
# 3. Procure "chat":{"id":123456789}
```

---

## 🎯 **ATALHOS DE EXECUÇÃO**

### **Menu Interativo**

```bash
.\MENU_PRINCIPAL.bat
```

### **Inicialização Rápida**

```bash
.\INICIAR_RAPIDO.bat
```

### **Execução Direta**

```bash
# Clique duplo nos arquivos .bat ou execute:
python main_oauth.py
```

---

## 🔄 **FLUXOS DE TRABALHO**

### **🆕 PRIMEIRO USO (Setup Completo)**

```bash
1. cd "C:\Users\User\OneDrive\Desktop\batano jogo\betano_analyzer"
2. pip install -r requirements.txt
3. playwright install chromium
4. python google_login_setup.py
5. notepad .env (configurar Telegram se quiser)
6. python main_oauth.py
```

### **💼 USO DIÁRIO**

```bash
1. cd "C:\Users\User\OneDrive\Desktop\batano jogo\betano_analyzer"
2. python main_oauth.py
```

### **🔧 MANUTENÇÃO SEMANAL**

```bash
1. python check_system.py
2. python google_login_setup.py (se OAuth expirar)
3. Backup: copy .env .env.backup
```

### **⚠️ RESOLUÇÃO DE PROBLEMAS**

```bash
1. python test_dependencies.py
2. pip install -r requirements.txt --force-reinstall
3. python google_login_setup.py
4. python main_oauth.py
```

---

## 📊 **VALORES PROGRAMADOS**

| Sistema             | Banca    | Aposta          | Método     |
| ------------------- | -------- | --------------- | ---------- |
| **Principal**       | R$ 2.000 | R$ 20-60 (1-3%) | Percentual |
| **Ultra Precision** | R$ 1.000 | R$ 25 fixo      | Fixa       |
| **OAuth Setup**     | R$ 100   | R$ 5-50         | Variável   |

---

## ⌨️ **ATALHOS DE TECLADO**

Durante execução:

- **Ctrl + C**: Parar sistema
- **Enter**: Continuar (quando solicitado)
- **Ctrl + Z**: Suspender (Windows)

---

## 📞 **COMANDOS DE DIAGNÓSTICO**

### **Status do Sistema**

```bash
python check_system.py
dir browser_data
dir session_data.json
type .env | findstr "OAUTH\|TELEGRAM"
```

### **Informações de Debug**

```bash
python --version
pip list | findstr "playwright\|telegram"
dir logs
powershell "Get-Content 'logs\betano_analyzer.log' -Tail 5"
```

---

## ⚡ **COMANDOS DE EMERGÊNCIA**

### **Parar Todos os Processos Python**

```bash
taskkill /f /im python.exe
```

### **Reset Completo**

```bash
rmdir /s browser_data
rmdir /s __pycache__
del session_data.json
del *.pyc
pip install -r requirements.txt --force-reinstall
python google_login_setup.py
```

### **Backup de Emergência**

```bash
xcopy . backup_%date%\ /E /I /H /Y
```

---

## 🎉 **EXECUÇÃO INSTANTÂNEA**

**Cole este comando no PowerShell para uso imediato:**

```powershell
cd "C:\Users\User\OneDrive\Desktop\batano jogo\betano_analyzer"; python main_oauth.py
```

**Sistema pronto para usar! 🚀**
