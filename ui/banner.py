import sys
import os
import pyfiglet
from colorama import Fore, Style
from core.utils import (
    console, MARSALA_LIGHT, GOLD, SUCCESS_GREEN, WARNING_AMBER,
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
    
    # Gerar arte ASCII
    ascii_banner = pyfiglet.figlet_format("SysCleaner", font="slant")
    
    # Exibir arte ASCII colorida com colorama
    print(Fore.RED + ascii_banner + Style.RESET_ALL)
    
    # Subtítulo e badge de permissão (sem emojis problemáticos)
    admin_text = "[ADM]" if is_admin() else "[USR]"
    admin_color = SUCCESS_GREEN if is_admin() else WARNING_AMBER
    
    console.print(
        f"[{admin_color}]{admin_text}[/{admin_color}] "
        f"[bold {GOLD}]Scanner & Limpeza de Sistema -- Windows[/bold {GOLD}]"
    )
    console.print(f"[{MARSALA_LIGHT}]" + "-" * 60 + f"[/{MARSALA_LIGHT}]")
    console.print()
