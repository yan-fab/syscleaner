"""
SysCleaner UI — Limpeza de Temporários e Caches
"""

import questionary
from prompt_toolkit.styles import Style as PtStyle
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn

from core.utils import (
    console, QUESTIONARY_STYLE,
    MARSALA, MARSALA_LIGHT, GOLD,
    SUCCESS_GREEN, WARNING_AMBER,
    format_size, press_enter_to_continue
)
from ui.banner import show_banner
from core.scanner import scan_temp_caches
from core.cleaner import clean_cache_folder


def show_temp_cleaner():
    show_banner()

    with console.status("[bold]Verificando arquivos temporários e caches...[/bold]"):
        results = scan_temp_caches()

    categories = {
        "system": "🖥️ Sistema",
        "browser": "🌐 Navegadores",
        "apps": "📱 Aplicativos",
        "dev": "🛠️ Desenvolvimento",
    }

    total_reclaimable = 0
    all_caches = []

    for cat_key, cat_name in categories.items():
        cat_items = [item for item in results if item.get("category") == cat_key]
        if not cat_items:
            continue

        table = Table(
            title=f"🗑️ Caches de {cat_name}",
            border_style=MARSALA_LIGHT,
            header_style=f"bold {GOLD}",
            title_style=f"bold {MARSALA}",
        )
        table.add_column("Nome", max_width=25)
        table.add_column("Caminho", max_width=55)
        table.add_column("Tamanho", justify="right", max_width=12)

        for item in cat_items:
            size_bytes = item.get("size_bytes", 0)
            size_display = item.get("size_display", format_size(size_bytes))
            table.add_row(
                item.get("name", "Desconhecido"),
                str(item.get("path", "")),
                size_display,
            )
            total_reclaimable += size_bytes
            all_caches.append(item)

        console.print(table)
        console.print()

    console.print(Panel(
        f"[bold {SUCCESS_GREEN}]Total de espaço que pode ser liberado: {format_size(total_reclaimable)}[/]",
        border_style=MARSALA,
        title="Espaço Recuperável",
        title_align="left",
    ))

    if not all_caches:
        console.print(f"[{WARNING_AMBER}]Nenhum arquivo temporário encontrado.[/{WARNING_AMBER}]")
        press_enter_to_continue()
        return

    style = PtStyle(QUESTIONARY_STYLE)

    choices = [
        questionary.Choice(
            title=f"{item.get('name', '?')} ({item.get('size_display', format_size(item.get('size_bytes', 0)))})",
            value=item,
            checked=True,
        )
        for item in all_caches
    ]

    selected = questionary.checkbox(
        "Selecione os caches que deseja limpar:",
        choices=choices,
        style=style,
    ).ask()

    if not selected:
        console.print(f"[{WARNING_AMBER}]Nenhum cache selecionado para limpeza.[/{WARNING_AMBER}]")
        press_enter_to_continue()
        return

    confirm = questionary.confirm(
        f"Tem certeza que deseja limpar {len(selected)} cache(s) selecionado(s)?",
        default=True,
        style=style,
        qmark="▸",
    ).ask()

    if not confirm:
        console.print(f"[{WARNING_AMBER}]Operação cancelada.[/{WARNING_AMBER}]")
        press_enter_to_continue()
        return

    total_freed = 0
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(complete_style=MARSALA),
        TaskProgressColumn(),
        console=console,
    ) as progress:
        task_id = progress.add_task("Limpando caches...", total=len(selected))
        for item in selected:
            progress.update(task_id, description=f"Limpando {item.get('name', '?')}...")
            path = item.get("path", "")
            if path:
                success, freed = clean_cache_folder(path)
                total_freed += freed
            progress.advance(task_id)

    console.print(Panel(
        f"[bold {SUCCESS_GREEN}]Limpeza concluída! Total de espaço liberado: {format_size(total_freed)}[/]",
        border_style=MARSALA,
        title="Resultado da Limpeza",
        title_align="left",
    ))

    press_enter_to_continue()
