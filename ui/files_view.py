"""
SysCleaner UI — Scanner de Arquivos Grandes
"""

import questionary
from prompt_toolkit.styles import Style as PtStyle
from rich.table import Table
from rich.panel import Panel

from core.utils import (
    console, MARSALA, MARSALA_LIGHT, GOLD, QUESTIONARY_STYLE,
    format_size, press_enter_to_continue,
    SUCCESS_GREEN, WARNING_AMBER
)
from core.scanner import scan_large_files
from core.cleaner import delete_files
from ui.banner import show_banner


def show_files_scanner():
    show_banner()

    style = PtStyle(QUESTIONARY_STYLE)

    min_size_str = questionary.text(
        "Tamanho mínimo do arquivo (MB):",
        default="50",
        style=style,
        qmark="▸",
    ).ask()

    try:
        min_size_mb = int(float(min_size_str))
    except (ValueError, TypeError):
        min_size_mb = 50

    paths_to_scan = [
        r"C:\Users\yanju",
        r"C:\ProgramData",
        r"C:\Program Files",
        r"C:\Program Files (x86)",
    ]

    with console.status(f"Buscando arquivos maiores que {min_size_mb} MB..."):
        large_files = scan_large_files(paths_to_scan, min_size_mb=min_size_mb)

    if not large_files:
        console.print(f"[{WARNING_AMBER}]Nenhum arquivo maior que {min_size_mb} MB encontrado.[/{WARNING_AMBER}]")
        press_enter_to_continue()
        return

    table = Table(
        title="📁 Maiores Arquivos Encontrados",
        title_style=f"bold {MARSALA}",
        header_style=f"bold {GOLD}",
        border_style=MARSALA_LIGHT,
    )
    table.add_column("#", justify="right", width=4)
    table.add_column("Nome", max_width=35)
    table.add_column("Tamanho", justify="right", max_width=12)
    table.add_column("Extensão", max_width=10)
    table.add_column("Caminho", max_width=60)

    total_size = 0
    ext_counts = {}

    for idx, f in enumerate(large_files, 1):
        size = f.get("size_bytes", 0)
        total_size += size
        ext = f.get("extension", "—") or "—"
        ext_counts[ext] = ext_counts.get(ext, 0) + 1

        table.add_row(
            str(idx),
            f.get("name", ""),
            f.get("size_display", format_size(size)),
            ext,
            f.get("path", ""),
        )

    console.print(table)
    console.print()

    ext_summary = ", ".join(f"{ext}: {count}" for ext, count in sorted(ext_counts.items(), key=lambda x: x[1], reverse=True))
    summary_text = (
        f"[bold]Total Encontrado:[/bold] {len(large_files)} arquivos\n"
        f"[bold]Tamanho Total:[/bold] {format_size(total_size)}\n"
        f"[bold]Por Extensão:[/bold] {ext_summary}"
    )

    console.print(Panel(
        summary_text,
        title="📊 Resumo",
        title_align="left",
        border_style=MARSALA,
    ))
    console.print()

    want_delete = questionary.confirm(
        "Deseja excluir algum destes arquivos?",
        default=False,
        style=style,
        qmark="▸",
    ).ask()

    if not want_delete:
        press_enter_to_continue()
        return

    choices = [
        questionary.Choice(
            title=f"{f['name']} ({f.get('size_display', format_size(f['size_bytes']))}) — {f['path']}",
            value=f,
        )
        for f in large_files
    ]

    files_to_delete = questionary.checkbox(
        "Selecione os arquivos para excluir (ATENÇÃO: irreversível):",
        choices=choices,
        style=style,
    ).ask()

    if not files_to_delete:
        console.print(f"[{WARNING_AMBER}]Nenhum arquivo selecionado.[/{WARNING_AMBER}]")
        press_enter_to_continue()
        return

    paths = [f["path"] for f in files_to_delete]

    with console.status("Excluindo arquivos selecionados..."):
        deleted_count, failed_count, bytes_freed = delete_files(paths)

    console.print(
        f"\n[{SUCCESS_GREEN}]✓ {deleted_count} arquivo(s) excluído(s). "
        f"Espaço liberado: {format_size(bytes_freed)}.[/{SUCCESS_GREEN}]"
    )
    if failed_count > 0:
        console.print(f"[{WARNING_AMBER}]⚠ {failed_count} arquivo(s) não puderam ser excluídos.[/{WARNING_AMBER}]")

    press_enter_to_continue()
