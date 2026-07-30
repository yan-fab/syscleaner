"""
SysCleaner — Aplicação TUI de Limpeza do Sistema Windows
Entrypoint principal com menu de navegação.
"""

import sys
import os
import questionary
from prompt_toolkit.styles import Style as PtStyle
from colorama import init as colorama_init

from core.utils import (
    console, QUESTIONARY_STYLE,
    MARSALA, GOLD, CREAM, MARSALA_LIGHT,
    clear_screen, is_admin
)
from ui.banner import show_banner
from ui.dashboard import show_dashboard
from ui.apps_view import show_apps_scanner
from ui.files_view import show_files_scanner
from ui.temp_view import show_temp_cleaner
from ui.registry_view import show_registry_scanner
from ui.health_view import show_disk_health


def main_menu():
    """Exibe o menu principal e retorna a escolha do usuário."""
    style = PtStyle(QUESTIONARY_STYLE)

    choices = [
        questionary.Choice("🖥️  Dashboard — Visão Geral do Sistema", value="dashboard"),
        questionary.Choice("📦 Scanner de Aplicativos Instalados",   value="apps"),
        questionary.Choice("📁 Scanner de Arquivos Grandes",         value="files"),
        questionary.Choice("🧹 Limpeza de Temporários e Caches",     value="temp"),
        questionary.Choice("🔍 Scanner de Registro (Chaves Órfãs)",  value="registry"),
        questionary.Choice("❤️  Saúde do Disco",                     value="health"),
        questionary.Separator("─" * 42),
        questionary.Choice("🚪 Sair",                                value="exit"),
    ]

    answer = questionary.select(
        "Escolha uma opção:",
        choices=choices,
        style=style,
        instruction="(Use ↑↓ para navegar, Enter para selecionar)",
        qmark="▸",
    ).ask()

    return answer


def run():
    """Loop principal da aplicação."""
    colorama_init(autoreset=True)

    # Forçar UTF-8 no terminal Windows
    if os.name == "nt":
        os.system("chcp 65001 > nul 2>&1")
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

    while True:
        try:
            show_banner()
            choice = main_menu()

            if choice is None or choice == "exit":
                clear_screen()
                console.print(
                    f"\n[gold]Obrigado por usar o SysCleaner![/gold] 🧹\n",
                    justify="center"
                )
                break

            elif choice == "dashboard":
                show_dashboard()

            elif choice == "apps":
                show_apps_scanner()

            elif choice == "files":
                show_files_scanner()

            elif choice == "temp":
                show_temp_cleaner()

            elif choice == "registry":
                show_registry_scanner()

            elif choice == "health":
                show_disk_health()

        except KeyboardInterrupt:
            clear_screen()
            console.print(
                f"\n[warning]Operação cancelada pelo usuário.[/warning]\n"
            )
            try:
                if questionary.confirm(
                    "Deseja sair do SysCleaner?",
                    default=False,
                    style=PtStyle(QUESTIONARY_STYLE),
                    qmark="▸"
                ).ask():
                    break
            except KeyboardInterrupt:
                break

        except Exception as e:
            console.print(f"\n[error]Erro inesperado: {e}[/error]\n")
            console.print("[dim]Retornando ao menu principal...[/dim]")
            import time
            time.sleep(2)


if __name__ == "__main__":
    run()
