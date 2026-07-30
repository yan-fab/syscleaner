from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress, BarColumn, TextColumn

from core.utils import (
    console, MARSALA, MARSALA_LIGHT, GOLD, WARNING_AMBER, ERROR_RED,
    format_gb, percentage, press_enter_to_continue
)
from core.scanner import scan_disk_info, scan_folder_sizes
from ui.banner import show_banner

def show_dashboard():
    show_banner()
    
    disk_info = scan_disk_info()
    if not disk_info:
        console.print("[red]Não foi possível obter informações do disco.[/red]")
        press_enter_to_continue()
        return

    total = disk_info.get('total_bytes', 0)
    used = disk_info.get('used_bytes', 0)
    free = disk_info.get('free_bytes', 0)

    info_text = (
        f"[bold]Modelo:[/bold] {disk_info.get('model', 'Desconhecido')}\n"
        f"[bold]Tamanho Total:[/bold] {format_gb(total)} GB\n"
        f"[bold]Espaço Usado:[/bold] {format_gb(used)} GB\n"
        f"[bold]Espaço Livre:[/bold] {format_gb(free)} GB"
    )
    
    console.print(Panel(
        info_text,
        title="💾 Informações do SSD", title_align="left",
        border_style=MARSALA
    ))
    
    usage_percent = (used / total) * 100 if total > 0 else 0
    
    color = MARSALA if usage_percent < 80 else (WARNING_AMBER if usage_percent <= 90 else ERROR_RED)
    
    with Progress(
        TextColumn("[progress.description]{task.description}"),
        BarColumn(complete_style=color, finished_style=color),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        console=console
    ) as progress:
        task = progress.add_task("Uso do Disco", total=100)
        progress.update(task, completed=usage_percent)
    
    console.print()
    
    folders_to_scan = [
        r"C:\Windows",
        r"C:\Program Files",
        r"C:\Program Files (x86)",
        r"C:\ProgramData",
        r"C:\Users"
    ]
    
    with console.status("Analisando pastas principais..."):
        folder_results = scan_folder_sizes(folders_to_scan)
    
    table = Table(
        title="📁 Distribuição por Pasta Principal",
        title_style=f"bold {MARSALA}",
        header_style=f"bold {GOLD}",
        border_style=MARSALA_LIGHT
    )
    table.add_column("Pasta")
    table.add_column("Tamanho", justify="right")
    table.add_column("Percentual do Total", justify="right")
    
    for res in folder_results:
        folder_size = res.get('size_bytes', 0)
        pct = percentage(folder_size, total)
        table.add_row(
            res.get('path', ''),
            f"{format_gb(folder_size)} GB",
            f"{pct:.1f}%"
        )
    
    console.print(table)
    press_enter_to_continue()
