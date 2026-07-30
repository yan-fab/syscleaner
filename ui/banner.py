import sys
import os
from colorama import Fore, Style
from core.utils import (
    console, MARSALA, MARSALA_LIGHT, GOLD, SUCCESS_GREEN, WARNING_AMBER,
    is_admin, clear_screen
)

def show_banner():
    clear_screen()

    # Forçar UTF-8 no stdout do Windows
    if os.name == 'nt':
        os.system('chcp 65001 > nul 2>&1')
        try:
            sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        except Exception:
            pass

    # Tentar gerar arte ASCII via pyfiglet com fallback seguro
    try:
        import pyfiglet
        ascii_banner = pyfiglet.figlet_format("SysCleaner", font="slant")
        print(Fore.RED + ascii_banner + Style.RESET_ALL)
    except Exception:
        console.print(f"[{MARSALA_LIGHT}]" + "=" * 60 + f"[/{MARSALA_LIGHT}]")
        console.print(f"                [bold {GOLD}]S Y S C L E A N E R[/bold {GOLD}]")
        console.print(f"[{MARSALA_LIGHT}]" + "=" * 60 + f"[/{MARSALA_LIGHT}]")

    # Subtítulo e badge de permissão
    admin_text = "[ADM]" if is_admin() else "[USR]"
    admin_color = SUCCESS_GREEN if is_admin() else WARNING_AMBER

    console.print(
        f"[{admin_color}]{admin_text}[/{admin_color}] "
        f"[bold {GOLD}]Scanner & Limpeza de Sistema -- Windows[/bold {GOLD}]"
    )
    console.print(f"[{MARSALA_LIGHT}]" + "-" * 60 + f"[/{MARSALA_LIGHT}]")
    console.print()
