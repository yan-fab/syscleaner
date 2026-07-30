# 🍷 SysCleaner — Aplicação TUI de Limpeza do Sistema (Windows)

[![License: MIT](https://img.shields.io/badge/License-MIT-955251.svg)](LICENSE)
[![Python 3.13+](https://img.shields.io/badge/Python-3.13+-D4A574.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows-7B9EB8.svg)](https://microsoft.com/windows)
[![Theme](https://img.shields.io/badge/Theme-Marsala%20%23955251-955251.svg)]()

> **SysCleaner** é uma aplicação interativa de terminal (TUI) elegante e potente para escanear, analisar e liberar espaço em sistemas Windows. Projetada com a sofisticada **Paleta de Cores Marsala** (`#955251`), menus responsivos e compilação standalone em `.exe`.

---

```
   _____            ________                          
  / ___/__  _______/ ____/ /__  ____ _____  ___  _____
  \__ \/ / / / ___/ /   / / _ \/ __ `/ __ \/ _ \/ ___/
 ___/ / /_/ (__  ) /___/ /  __/ /_/ / / / /  __/ /    
/____/\__, /____/\____/_/\___/\__,_/_/ /_/\___/_/     
     /____/                                           

[ADM] Scanner & Limpeza de Sistema -- Windows
------------------------------------------------------------
```

---

## ✨ Funcionalidades

- 🖥️ **Dashboard do Sistema**: Visão geral completa do SSD (modelo, capacidade total, espaço usado e livre com barra de progresso visual de uso do disco) e distribuição de tamanho das pastas principais.
- 📦 **Scanner de Aplicativos Instalados**: Lista todos os softwares do Painel de Controle ordenados por tamanho. Suporta desinstalação silenciosa de pacotes MSI com confirmações interativas de segurança.
- 📁 **Scanner de Arquivos Grandes**: Localiza os maiores arquivos no disco (padrão > 50 MB), exibindo ranking dos 50 maiores, estatísticas por extensão de arquivo e exclusão seletiva.
- 🧹 **Limpeza de Temporários & Caches**: Limpeza inteligente de caches do sistema (`%TEMP%`, `Windows\Temp`, `Prefetch`), navegadores (Chrome, Edge), apps (Spotify, Discord, Roblox, Steam) e gerenciadores de pacotes (`pip`, `npm`, `nuget`).
- 🔍 **Scanner de Registro (Chaves Órfãs)**: Identifica e remove entradas do registro de programas desinstalados que deixaram rastros.
- ❤️ **Saúde do Disco**: Monitoramento de status SMART do SSD/HDD, integridade do volume e histórico recente de erros do sistema.

---

## 🎨 Paleta de Cores Marsala

A interface utiliza uma paleta visual harmoniosa e exclusiva baseada no tom **Marsala**:

| Tom | Hexadecimal | Uso na Aplicação |
|---|---|---|
| **Marsala Principal** | `#955251` | Títulos, bordas de painéis e barras de progresso |
| **Marsala Claro** | `#B87373` | Bordas de tabelas e linhas separadoras |
| **Marsala Escuro** | `#6B3A3A` | Subtítulos e destaques |
| **Ouro** | `#D4A574` | Cabeçalhos de tabelas e seleção ativa no menu |
| **Creme / Branco Quente** | `#F5E6D3` | Textos e rótulos do sistema |

---

## 🛠️ Tecnologias Utilizadas

- **[Questionary](https://github.com/tmbo/questionary)** — Menus navegáveis por setas (`↑` `↓`), checkboxes para seleção múltipla e diálogos de confirmação.
- **[Rich](https://github.com/Textualize/rich)** — Renderização de tabelas ricas, painéis informativos e barras de progresso.
- **[PyFiglet](https://github.com/pwaller/pyfiglet)** — Banners em arte ASCII para o cabeçalho.
- **[Colorama](https://github.com/tartley/colorama)** — Suporte de cores ANSI no terminal Windows.
- **[PyInstaller](https://pyinstaller.org/)** — Compilação em executável único `.exe` standalone.

---

## 🚀 Como Usar

### Opção 1: Executável Standalone (`.exe`)
Baixe a versão mais recente na aba de **[Releases](https://github.com/yan-fab/syscleaner/releases)**. Não requer instalação nem Python no computador.

### Opção 2: Executando via Código Fonte

1. Clone o repositório:
   ```bash
   git clone https://github.com/yan-fab/syscleaner.git
   cd syscleaner
   ```

2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Execute a aplicação:
   ```bash
   python app.py
   ```
   *Ou clique duas vezes no arquivo `run.bat`.*

---

## 🏗️ Como Compilar o `.exe`

Para gerar um novo executável compilado via PyInstaller:

```bash
build.bat
```
O executável compilado será gerado em `dist/SysCleaner.exe`.

---

## 📝 Licença

Este projeto está sob a licença [MIT](LICENSE).
