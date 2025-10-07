# 🚀 GUIA COMPLETO PASSO A PASSO - BETANO ANALYZER

## Sistema de Análise de Padrões para Baccarat

---

## 📋 **ÍNDICE**

1. [Preparação do Sistema](#preparação)
2. [Configuração Inicial](#configuração)
3. [Configuração do Telegram](#telegram)
4. [Configuração OAuth Google](#oauth)
5. [Execução do Sistema](#execução)
6. [Comandos Principais](#comandos)
7. [Resolução de Problemas](#problemas)
8. [Personalização](#personalização)

---

## 🔧 **1. PREPARAÇÃO DO SISTEMA** {#preparação}

### **PASSO 1.1: Verificar Python**

```bash
# Abrir PowerShell como Administrador
# Pressione Win + X, selecione "Windows PowerShell (Admin)"

# Verificar se Python está instalado
python --version
# Deve mostrar: Python 3.8+ (ex: Python 3.13.7)

# Se não tiver Python, baixe em: https://python.org
```

### **PASSO 1.2: Navegar para o Projeto**

```bash
# Navegar para o diretório do projeto
cd "C:\Users\User\OneDrive\Desktop\batano jogo\betano_analyzer"

# Verificar se está no diretório correto
dir
# Deve mostrar os arquivos: main.py, requirements.txt, etc.
```

### **PASSO 1.3: Instalar Dependências**

```bash
# Atualizar o pip
python -m pip install --upgrade pip

# Instalar todas as bibliotecas necessárias
pip install -r requirements.txt

# Instalar navegador para automação
playwright install chromium

# Verificar se tudo foi instalado
python test_dependencies.py
```

---

## ⚙️ **2. CONFIGURAÇÃO INICIAL** {#configuração}

### **PASSO 2.1: Verificar Arquivos de Configuração**

```bash
# Verificar se arquivo .env existe
dir *.env

# Se não existir, criar a partir do exemplo
copy .env.example .env
```

### **PASSO 2.2: Configurar Valores de Aposta**

```bash
# Editar arquivo de configuração (use Bloco de Notas)
notepad config\settings.py

# Ou ver as configurações atuais
type config\settings.py | findstr "BANKROLL_CONFIG" -A 10
```

**Valores atuais programados:**

- **Banca inicial**: R$ 2.000,00
- **Aposta mínima**: R$ 20,00 (1% da banca)
- **Aposta máxima**: R$ 60,00 (3% da banca)
- **Stop loss**: -15%
- **Take profit**: +25%

---

## 📱 **3. CONFIGURAÇÃO DO TELEGRAM** {#telegram}

### **PASSO 3.1: Criar Bot no Telegram**

```bash
# 1. Abrir Telegram no celular/computador
# 2. Procurar por: @BotFather
# 3. Enviar comando: /newbot
# 4. Seguir instruções para criar o bot
# 5. COPIAR O TOKEN (ex: 123456789:ABC...)
```

### **PASSO 3.2: Descobrir Chat ID**

```bash
# 1. Enviar qualquer mensagem para seu bot
# 2. Abrir no navegador (substitua SEU_TOKEN):
#    https://api.telegram.org/botSEU_TOKEN/getUpdates
# 3. Procurar por "chat":{"id":123456789
# 4. COPIAR O NÚMERO (seu chat_id)
```

### **PASSO 3.3: Configurar no Sistema**

```bash
# Editar arquivo .env
notepad .env

# Substituir as linhas:
# TELEGRAM_BOT_TOKEN=seu_token_real_aqui
# TELEGRAM_CHAT_ID=seu_chat_id_real_aqui
```

**Exemplo do .env:**

```properties
TELEGRAM_BOT_TOKEN=123456789:ABC-DEF1234ghIkl-zyx57W2v1u123ew11
TELEGRAM_CHAT_ID=987654321
```

---

## 🔐 **4. CONFIGURAÇÃO OAUTH GOOGLE (MÉTODO SEGURO)** {#oauth}

### **PASSO 4.1: Executar Configurador OAuth**

```bash
# Executar configurador (PRIMEIRA VEZ)
python google_login_setup.py
```

**O que acontece:**

1. 🌐 Abre navegador automaticamente
2. 🔐 Preenche email: `Contato.royalclubms@gmail.com`
3. ⚠️ **VOCÊ digita a senha manualmente**
4. 📱 Completa 2FA se necessário
5. 🎰 Sistema acessa Betano automaticamente
6. ✅ Salva sessão para próximas execuções

### **PASSO 4.2: Seguir Instruções na Tela**

```bash
# O sistema vai mostrar instruções como:
# "Digite sua senha do Google..."
# "Pressione ENTER quando terminar..."
#
# SIGA TODAS as instruções que aparecem na tela
```

### **PASSO 4.3: Verificar Configuração**

```bash
# Verificar se arquivos foram criados
dir browser_data
dir session_data.json

# Verificar configuração OAuth
type .env | findstr "OAUTH"
```

---

## 🚀 **5. EXECUÇÃO DO SISTEMA** {#execução}

### **OPÇÃO A: Sistema OAuth (RECOMENDADO)**

```bash
# Executar sistema principal com OAuth Google
python main_oauth.py
```

### **OPÇÃO B: Sistema Tradicional**

```bash
# Executar versão corrigida (sem OAuth)
python main_fixed.py
```

### **OPÇÃO C: Ultra Precision Bot**

```bash
# Sistema de ultra precisão (manual)
python ultra_precision_bot.py
```

### **OPÇÃO D: Bot Interativo do Telegram**

```bash
# Bot interativo via Telegram
python telegram_bot_interativo.py
```

---

## 📋 **6. COMANDOS PRINCIPAIS** {#comandos}

### **6.1: Comandos de Instalação**

```bash
# Instalar dependências básicas
pip install -r requirements.txt

# Instalar navegador
playwright install chromium

# Instalar dependência específica
pip install playwright python-telegram-bot pandas numpy

# Verificar instalação
python test_dependencies.py
```

### **6.2: Comandos de Configuração**

```bash
# Configurar OAuth (primeira vez ou reconfigurar)
python google_login_setup.py

# Testar login seguro
python test_secure_login.py

# Verificar sistema
python check_system.py
```

### **6.3: Comandos de Execução**

```bash
# Sistema principal OAuth
python main_oauth.py

# Sistema corrigido
python main_fixed.py

# Ultra precision (manual)
python ultra_precision_bot.py

# Sistema interativo
python telegram_bot_interativo.py

# Análise de padrões
python analyze_betano.py

# Sistema automático
python bot_automatico.py

# Sistema start completo
python START_SYSTEM.py
```

### **6.4: Comandos de Teste**

```bash
# Testar todas as dependências
python test_dependencies.py

# Testar sistema completo
python test_system.py

# Executar todos os testes
python run_all_tests.py

# Testar login seguro
python test_secure_login.py
```

### **6.5: Comandos de Análise**

```bash
# Análise Big Road
python big_road_analyzer.py

# Análise Evolution Gaming
python evolution_baccarat_analyzer.py

# Análise de confluência
python confluence_system.py

# Padrões Evolution
python evolution_patterns.py

# Multi-mesa
python multi_mesa_analyzer.py

# Backtesting
python backtesting.py
```

### **6.6: Comandos Utilitários**

```bash
# Dashboard web
python dashboard_web.py

# Gerenciar credenciais
python secure_credentials_manager.py

# Limpar cache
rmdir /s browser_data

# Ver logs
type logs\betano_analyzer.log

# Backup configurações
copy .env .env.backup
```

---

## ⚠️ **7. RESOLUÇÃO DE PROBLEMAS** {#problemas}

### **7.1: Erro "Módulo não encontrado"**

```bash
# Reinstalar dependências
pip install -r requirements.txt
playwright install chromium

# Verificar instalação
python test_dependencies.py
```

### **7.2: Erro de Timeout/Conexão**

```bash
# Usar sistema com timeout aumentado
python main_fixed.py

# Ou reconfigurar OAuth
python google_login_setup.py
```

### **7.3: Erro de Encoding/Emojis**

```bash
# Usar versão sem emojis
python main_oauth.py

# Ou versão corrigida
python main_fixed.py
```

### **7.4: OAuth Expirado**

```bash
# Reconfigurar sessão OAuth
python google_login_setup.py

# Limpar dados antigos
rmdir /s browser_data
del session_data.json
```

### **7.5: Telegram não Funciona**

```bash
# Verificar configuração
type .env | findstr "TELEGRAM"

# Testar bot
# Envie /start para seu bot no Telegram

# Recriar bot se necessário
# @BotFather -> /newbot
```

### **7.6: Erro de Permissão**

```bash
# Executar PowerShell como Administrador
# Win + X -> "Windows PowerShell (Admin)"

# Ou mudar política de execução
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## 🎯 **8. PERSONALIZAÇÃO** {#personalização}

### **8.1: Alterar Valores de Aposta**

```bash
# Editar configurações principais
notepad config\settings.py

# Alterar linha ~40-45:
# "INITIAL": 5000.00,        # Sua banca
# "MAX_BET_PERCENT": 2.0,    # % máximo
# "MIN_BET_PERCENT": 1.0,    # % mínimo
```

### **8.2: Ultra Precision - Aposta Fixa**

```bash
# Editar ultra precision bot
notepad ultra_precision_bot.py

# Alterar linha ~60:
# 'bet_amount': 50.00,  # Valor fixo desejado
```

### **8.3: Configurar Confiança Mínima**

```bash
# Editar .env
notepad .env

# Alterar:
# MIN_CONFIDENCE=85  # Confiança mínima (65-95)
```

### **8.4: Personalizar Intervalo de Verificação**

```bash
# Editar .env
notepad .env

# Alterar:
# CHECK_INTERVAL=5  # Segundos entre verificações
```

---

## 🔄 **9. FLUXO DE USO DIÁRIO**

### **9.1: Primeira Execução (Setup Completo)**

```bash
# 1. Navegar para diretório
cd "C:\Users\User\OneDrive\Desktop\batano jogo\betano_analyzer"

# 2. Instalar dependências
pip install -r requirements.txt
playwright install chromium

# 3. Configurar OAuth
python google_login_setup.py

# 4. Configurar Telegram (opcional)
notepad .env

# 5. Executar sistema
python main_oauth.py
```

### **9.2: Uso Normal (Após Setup)**

```bash
# 1. Navegar para diretório
cd "C:\Users\User\OneDrive\Desktop\batano jogo\betano_analyzer"

# 2. Executar sistema
python main_oauth.py

# OU sistema manual
python ultra_precision_bot.py
```

### **9.3: Manutenção Semanal**

```bash
# 1. Reconfigurar OAuth (se necessário)
python google_login_setup.py

# 2. Verificar sistema
python check_system.py

# 3. Fazer backup
copy .env .env.backup
copy session_data.json session_backup.json
```

---

## 📊 **10. SISTEMAS DISPONÍVEIS**

| Sistema             | Comando                             | Descrição                  | Automação     |
| ------------------- | ----------------------------------- | -------------------------- | ------------- |
| **OAuth Principal** | `python main_oauth.py`              | Sistema completo com OAuth | ✅ Total      |
| **Fixed Principal** | `python main_fixed.py`              | Sistema corrigido          | ✅ Total      |
| **Ultra Precision** | `python ultra_precision_bot.py`     | Alta precisão manual       | ❌ Manual     |
| **Telegram Bot**    | `python telegram_bot_interativo.py` | Controle via Telegram      | 🔄 Semi-auto  |
| **Bot Automático**  | `python bot_automatico.py`          | Automação completa         | ✅ Total      |
| **Análise Only**    | `python analyze_betano.py`          | Apenas análise             | ❌ Observação |

---

## 🎯 **11. COMANDOS RÁPIDOS (RESUMO)**

```bash
# SETUP INICIAL (PRIMEIRA VEZ)
cd "C:\Users\User\OneDrive\Desktop\batano jogo\betano_analyzer"
pip install -r requirements.txt
playwright install chromium
python google_login_setup.py
python main_oauth.py

# USO DIÁRIO
cd "C:\Users\User\OneDrive\Desktop\batano jogo\betano_analyzer"
python main_oauth.py

# RECONFIGURAR (SE NECESSÁRIO)
python google_login_setup.py

# TESTAR SISTEMA
python test_dependencies.py
python check_system.py

# MODO MANUAL (ULTRA PRECISÃO)
python ultra_precision_bot.py

# VERIFICAR LOGS
type logs\betano_analyzer.log

# BACKUP CONFIGURAÇÕES
copy .env .env.backup
```

---

## ⚡ **12. ATALHOS DE TECLADO**

Durante a execução:

- **Ctrl + C**: Parar sistema
- **Enter**: Continuar (quando solicitado)
- **Ctrl + Z**: Suspender (Windows)

---

## 📞 **13. SUPORTE E LOGS**

```bash
# Ver logs em tempo real
Get-Content logs\betano_analyzer.log -Wait

# Ver últimas 50 linhas do log
Get-Content logs\betano_analyzer.log -Tail 50

# Verificar status do sistema
python check_system.py

# Ver configurações atuais
type .env
type config\settings.py
```

---

## 🎉 **EXECUÇÃO RÁPIDA - COPY & PASTE**

Para usar imediatamente:

```bash
cd "C:\Users\User\OneDrive\Desktop\batano jogo\betano_analyzer" && python main_oauth.py
```

**Sistema completo pronto para uso! 🚀**
