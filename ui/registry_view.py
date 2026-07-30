"""
SysCleaner UI — Scanner de Registro (Chaves Órfãs)
"""

import questionary
from prompt_toolkit.styles import Style as PtStyle
from rich.table import Table
from rich.panel import Panel

from core.utils import (
    console, QUESTIONARY_STYLE,
    MARSALA, MARSALA_LIGHT, GOLD,
    SUCCESS_GREEN, WARNING_AMBER, ERROR_RED,
    press_enter_to_continue
)
from ui.banner import show_banner
from core.scanner import scan_orphan_registry
from core.cleaner import remove_registry_key


def show_registry_scanner():
    show_banner()

    with console.status("[bold]Procurando por chaves de registro órfãs...[/bold]"):
        orphans = scan_orphan_registry()

    if not orphans:
        console.print(Panel(
            f"[bold {SUCCESS_GREEN}]Nenhuma chave órfã encontrada! O registro está limpo.[/]",
            border_style=MARSALA,
            title="✅ Verificação Concluída",
            title_align="left",
        ))
        press_enter_to_continue()
        return

    table = Table(
        title="🔍 Chaves de Registro Órfãs",
        border_style=MARSALA_LIGHT,
        header_style=f"bold {GOLD}",
        title_style=f"bold {MARSALA}",
    )
    table.add_column("#", justify="right", width=4)
    table.add_column("Nome do Programa", max_width=35)
    table.add_column("Chave", max_width=50)
    table.add_column("Local de Instalação", max_width=40)

    for i, item in enumerate(orphans, 1):
        table.add_row(
            str(i),
            item.get("name", "Desconhecido"),
            item.get("key_path", ""),
            item.get("install_location", "—"),
        )

    console.print(table)
    console.print(f"\n[dim]Total: {len(orphans)} chave(s) órfã(s) encontrada(s).[/dim]\n")

    style = PtStyle(QUESTIONARY_STYLE)

    confirm_remove = questionary.confirm(
        "Deseja remover alguma chave órfã?",
        default=False,
        style=style,
        qmark="▸",
    ).ask()

    if not confirm_remove:
        press_enter_to_continue()
        return

    choices = [
        questionary.Choice(
            title=f"{item.get('name', '?')} — {item.get('key_path', '')}",
            value=item,
        )
        for item in orphans
    ]

    selected = questionary.checkbox(
        "Selecione as chaves que deseja remover:",
        choices=choices,
        style=style,
    ).ask()

    if not selected:
        console.print(f"[{WARNING_AMBER}]Nenhuma chave selecionada.[/{WARNING_AMBER}]")
        press_enter_to_continue()
        return

    removed_count = 0
    failed_count = 0

    with console.status("[bold]Removendo chaves de registro...[/bold]"):
        for item in selected:
            key_path = item.get("key_path", "")
            if key_path:
                success, message = remove_registry_key(key_path)
                if success:
                    removed_count += 1
                else:
                    failed_count += 1
                    console.print(f"  [{ERROR_RED}]✗ {message}[/{ERROR_RED}]")

    console.print(Panel(
        f"[bold {SUCCESS_GREEN}]{removed_count} chave(s) de registro removida(s) com sucesso![/]",
        border_style=MARSALA,
        title="Resumo da Remoção",
        title_align="left",
    ))

    press_enter_to_continue()
