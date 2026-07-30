"""
SysCleaner UI — Saúde do Disco
"""

from rich.table import Table
from rich.panel import Panel

from core.utils import (
    console,
    MARSALA, MARSALA_LIGHT, GOLD,
    SUCCESS_GREEN, ERROR_RED, WARNING_AMBER,
    press_enter_to_continue
)
from ui.banner import show_banner
from core.scanner import scan_disk_health


def show_disk_health():
    show_banner()

    with console.status("[bold]Verificando a saúde do disco...[/bold]"):
        health_info = scan_disk_health()

    if not health_info:
        console.print(f"[{ERROR_RED}]Não foi possível obter informações da saúde do disco.[/{ERROR_RED}]")
        press_enter_to_continue()
        return

    smart_status = health_info.get("smart_status", "Desconhecido")
    volume_status = health_info.get("volume_status", "Desconhecido")

    if smart_status.lower() in ("healthy", "ok"):
        smart_color = SUCCESS_GREEN
        smart_icon = "✅"
    else:
        smart_color = ERROR_RED
        smart_icon = "❌"

    if volume_status.lower() in ("healthy", "ok"):
        vol_color = SUCCESS_GREEN
    else:
        vol_color = WARNING_AMBER

    content = (
        f"[bold]Modelo do Disco:[/bold]  {health_info.get('model', 'Desconhecido')}\n"
        f"[bold]Tipo de Mídia:[/bold]    {health_info.get('media_type', 'Desconhecido')}\n"
        f"[bold]Status SMART:[/bold]     {smart_icon} [{smart_color}]{smart_status}[/{smart_color}]\n"
        f"[bold]Status do Volume:[/bold] [{vol_color}]{volume_status}[/{vol_color}]"
    )

    console.print(Panel(
        content,
        border_style=MARSALA,
        title="❤️ Saúde do Disco",
        title_align="left",
    ))
    console.print()

    disk_errors = health_info.get("disk_errors", [])
    if disk_errors:
        table = Table(
            title="⚠️ Erros de Disco Encontrados",
            border_style=MARSALA_LIGHT,
            header_style=f"bold {GOLD}",
            title_style=f"bold {MARSALA}",
        )
        table.add_column("#", justify="right", width=4)
        table.add_column("Descrição do Erro")

        for idx, error in enumerate(disk_errors, 1):
            # disk_errors pode ser lista de strings ou lista de dicts
            if isinstance(error, dict):
                msg = error.get("message", str(error))
            else:
                msg = str(error)
            table.add_row(str(idx), msg)

        console.print(table)
    else:
        console.print(
            f"[{SUCCESS_GREEN}]✅ Nenhum erro de disco encontrado nos logs do sistema.[/{SUCCESS_GREEN}]"
        )

    console.print()
    press_enter_to_continue()
