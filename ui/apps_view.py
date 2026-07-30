"""
SysCleaner UI — Scanner de Aplicativos Instalados
"""

import questionary
from prompt_toolkit.styles import Style as PtStyle
from rich.table import Table

from core.utils import (
    console, MARSALA, MARSALA_LIGHT, GOLD, QUESTIONARY_STYLE,
    format_size, press_enter_to_continue,
    SUCCESS_GREEN, ERROR_RED
)
from core.scanner import scan_installed_apps
from core.cleaner import uninstall_app
from ui.banner import show_banner


def show_apps_scanner():
    show_banner()

    with console.status("[bold]Escaneando aplicativos instalados...[/bold]"):
        apps = scan_installed_apps()

    if not apps:
        console.print("[warning]Nenhum aplicativo encontrado.[/warning]")
        press_enter_to_continue()
        return

    table = Table(
        title="📦 Aplicativos Instalados",
        title_style=f"bold {MARSALA}",
        header_style=f"bold {GOLD}",
        border_style=MARSALA_LIGHT,
        show_lines=False,
    )
    table.add_column("#", justify="right", width=4)
    table.add_column("Nome", max_width=40)
    table.add_column("Versão", max_width=15)
    table.add_column("Tamanho", justify="right", max_width=12)
    table.add_column("Publisher", max_width=25)

    for idx, app in enumerate(apps, 1):
        size_mb = app.get("size_mb", 0)
        if size_mb > 0:
            size_display = f"{size_mb:.1f} MB"
        else:
            size_display = "—"
        table.add_row(
            str(idx),
            app.get("name", ""),
            app.get("version", ""),
            size_display,
            app.get("publisher", ""),
        )

    console.print(table)
    console.print(f"\n[dim]Total: {len(apps)} aplicativos encontrados.[/dim]\n")

    style = PtStyle(QUESTIONARY_STYLE)

    want_uninstall = questionary.confirm(
        "Deseja desinstalar algum aplicativo?",
        default=False,
        style=style,
        qmark="▸",
    ).ask()

    if not want_uninstall:
        press_enter_to_continue()
        return

    # Filtrar apps com GUID válido (formato {GUID})
    uninstallable_apps = [
        app for app in apps
        if app.get("guid", "").startswith("{") and app.get("uninstall_string")
    ]

    if not uninstallable_apps:
        console.print("[warning]Nenhum aplicativo com desinstalação MSI silenciosa disponível.[/warning]")
        press_enter_to_continue()
        return

    choices = [
        questionary.Choice(
            title=f"{app['name']} ({app.get('size_mb', 0):.1f} MB)",
            value=app
        )
        for app in uninstallable_apps
    ]

    selected = questionary.checkbox(
        "Selecione os aplicativos para desinstalar:",
        choices=choices,
        style=style,
    ).ask()

    if not selected:
        console.print("[warning]Nenhum aplicativo selecionado.[/warning]")
        press_enter_to_continue()
        return

    success_count = 0
    fail_count = 0

    for app in selected:
        name = app["name"]
        guid = app["guid"]

        confirm = questionary.confirm(
            f"Confirma a desinstalação de '{name}'?",
            default=False,
            style=style,
            qmark="▸",
        ).ask()

        if not confirm:
            console.print(f"[dim]Pulando {name}...[/dim]")
            continue

        with console.status(f"Desinstalando {name}..."):
            success, message = uninstall_app(guid, name)

        if success:
            console.print(f"  [{SUCCESS_GREEN}]✓ {message}[/{SUCCESS_GREEN}]")
            success_count += 1
        else:
            console.print(f"  [{ERROR_RED}]✗ {message}[/{ERROR_RED}]")
            fail_count += 1

    console.print(f"\n[bold]Resumo:[/bold] {success_count} desinstalado(s), {fail_count} falha(s).")
    press_enter_to_continue()
