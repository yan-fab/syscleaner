"""
SysCleaner — Utilitários e Paleta de Cores Marsala
Constantes de cor, helpers de formatação e wrappers de sistema.
"""

import os
import sys
import ctypes
import subprocess
from rich.console import Console
from rich.theme import Theme
from colorama import init as colorama_init, Fore, Style as CStyle

# ── Inicializa colorama para Windows ──
colorama_init(autoreset=True)

# ══════════════════════════════════════════════════════════════
#  PALETA DE CORES MARSALA
# ══════════════════════════════════════════════════════════════

MARSALA          = "#955251"
MARSALA_LIGHT    = "#B87373"
MARSALA_DARK     = "#6B3A3A"
MARSALA_DEEP     = "#4A2828"
GOLD             = "#D4A574"
CREAM            = "#F5E6D3"
WARM_WHITE       = "#FAF0E6"
SOFT_GRAY        = "#A89090"
SUCCESS_GREEN    = "#7D9D6F"
WARNING_AMBER    = "#D4A04A"
ERROR_RED        = "#C44E4E"
INFO_BLUE        = "#7B9EB8"

# ── Tema Rich personalizado com cores Marsala ──
MARSALA_THEME = Theme({
    "marsala":        f"bold {MARSALA}",
    "marsala.light":  MARSALA_LIGHT,
    "marsala.dark":   f"bold {MARSALA_DARK}",
    "marsala.deep":   MARSALA_DEEP,
    "gold":           f"bold {GOLD}",
    "cream":          CREAM,
    "warm":           WARM_WHITE,
    "soft":           SOFT_GRAY,
    "success":        f"bold {SUCCESS_GREEN}",
    "warning":        f"bold {WARNING_AMBER}",
    "error":          f"bold {ERROR_RED}",
    "info":           f"bold {INFO_BLUE}",
    "header":         f"bold {MARSALA} on {MARSALA_DEEP}",
    "title":          f"bold {GOLD}",
    "subtitle":       f"italic {MARSALA_LIGHT}",
    "label":          f"bold {CREAM}",
    "value":          WARM_WHITE,
    "dim":            f"dim {SOFT_GRAY}",
    "bar.complete":   MARSALA,
    "bar.finished":   SUCCESS_GREEN,
    "progress.percentage": f"bold {GOLD}",
})

# ── Console Rich global com tema Marsala ──
console = Console(theme=MARSALA_THEME)

# ── Estilo questionary com cores Marsala ──
QUESTIONARY_STYLE = [
    ("qmark", f"fg:{GOLD} bold"),
    ("question", f"fg:{CREAM} bold"),
    ("answer", f"fg:{GOLD} bold"),
    ("pointer", f"fg:{MARSALA} bold"),
    ("highlighted", f"fg:{GOLD} bold"),
    ("selected", f"fg:{SUCCESS_GREEN}"),
    ("separator", f"fg:{MARSALA_LIGHT}"),
    ("instruction", f"fg:{SOFT_GRAY}"),
    ("text", f"fg:{CREAM}"),
]

# ══════════════════════════════════════════════════════════════
#  HELPERS DE FORMATAÇÃO
# ══════════════════════════════════════════════════════════════

def format_size(size_bytes: float) -> str:
    """Converte bytes para formato legível (KB, MB, GB)."""
    if size_bytes is None or size_bytes == 0:
        return "0 B"
    units = ["B", "KB", "MB", "GB", "TB"]
    idx = 0
    size = float(size_bytes)
    while size >= 1024 and idx < len(units) - 1:
        size /= 1024
        idx += 1
    return f"{size:.2f} {units[idx]}"

def format_gb(size_bytes: float) -> float:
    """Converte bytes para GB arredondado."""
    if size_bytes is None or size_bytes == 0:
        return 0.0
    return round(size_bytes / (1024 ** 3), 2)

def format_mb(size_bytes: float) -> float:
    """Converte bytes para MB arredondado."""
    if size_bytes is None or size_bytes == 0:
        return 0.0
    return round(size_bytes / (1024 ** 2), 2)

def percentage(used: float, total: float) -> float:
    """Calcula percentual de uso."""
    if total == 0:
        return 0.0
    return round((used / total) * 100, 1)

# ══════════════════════════════════════════════════════════════
#  HELPERS DE SISTEMA
# ══════════════════════════════════════════════════════════════

def is_admin() -> bool:
    """Verifica se o processo atual tem privilégios de Administrador."""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin() != 0
    except Exception:
        return False

def request_admin():
    """Re-executa o script com elevação de administrador."""
    if not is_admin():
        console.print(
            "\n[warning]⚠ Esta operação requer privilégios de Administrador.[/warning]"
        )
        console.print("[dim]Solicitando elevação...[/dim]\n")
        ctypes.windll.shell32.ShellExecuteW(
            None, "runas", sys.executable, " ".join(sys.argv), None, 1
        )
        sys.exit(0)

def run_powershell(command: str, as_admin: bool = False) -> str:
    """
    Executa um comando PowerShell e retorna a saída como string.
    Se as_admin=True, tenta executar com elevação (requer UAC).
    """
    ps_args = [
        "powershell",
        "-NoProfile",
        "-ExecutionPolicy", "Bypass",
        "-Command", command
    ]
    try:
        result = subprocess.run(
            ps_args,
            capture_output=True,
            text=True,
            timeout=120,
            encoding="utf-8",
            errors="replace"
        )
        return result.stdout.strip()
    except subprocess.TimeoutExpired:
        return "[TIMEOUT] O comando demorou mais de 120 segundos."
    except Exception as e:
        return f"[ERRO] {str(e)}"

def run_powershell_script(script_content: str) -> str:
    """
    Executa um bloco de script PowerShell completo.
    Cria um arquivo temporário, executa, e retorna a saída.
    """
    import tempfile
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".ps1", delete=False, encoding="utf-8"
    ) as f:
        f.write(script_content)
        tmp_path = f.name
    try:
        result = subprocess.run(
            [
                "powershell", "-NoProfile",
                "-ExecutionPolicy", "Bypass",
                "-File", tmp_path
            ],
            capture_output=True,
            text=True,
            timeout=300,
            encoding="utf-8",
            errors="replace"
        )
        return result.stdout.strip()
    except subprocess.TimeoutExpired:
        return "[TIMEOUT] O script demorou mais de 300 segundos."
    except Exception as e:
        return f"[ERRO] {str(e)}"
    finally:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass

def clear_screen():
    """Limpa o terminal."""
    os.system("cls" if os.name == "nt" else "clear")

def press_enter_to_continue():
    """Espera o usuário pressionar Enter para continuar."""
    console.print(f"\n[soft]Pressione [gold]Enter[/gold] para voltar ao menu...[/soft]")
    input()
