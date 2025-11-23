"""
Utilidades para I/O y formateo de salida.
"""

from rich.console import Console
from rich.table import Table
from typing import Optional, List

console = Console()


def print_header(text: str, width: int = 70) -> None:
    """Imprime un header con formato."""
    console.print(f"\n{'=' * width}")
    console.print(f"[bold blue]{text}[/bold blue]")
    console.print(f"{'=' * width}\n")


def print_user_info(user_name: str, message_count: int = 0) -> None:
    """Imprime información del usuario."""
    if message_count > 0:
        console.print(f"[bold cyan]👤 Usuario: {user_name}[/bold cyan] ({message_count} mensajes)")
    else:
        console.print(f"[bold cyan]👤 Usuario: {user_name}[/bold cyan]")


def print_assistant_response(response: str) -> None:
    """Imprime respuesta del asistente con formato."""
    console.print(f"[bold green]Asistente:[/bold green] {response}")


def print_user_message(message: str) -> None:
    """Imprime mensaje del usuario con formato."""
    console.print(f"[bold yellow]Tú:[/bold yellow] {message}")


def print_error(error_msg: str) -> None:
    """Imprime mensaje de error con formato."""
    console.print(f"[bold red]❌ Error:[/bold red] {error_msg}")


def print_warning(warning_msg: str) -> None:
    """Imprime mensaje de advertencia."""
    console.print(f"[bold orange]⚠️ Advertencia:[/bold orange] {warning_msg}")


def print_success(success_msg: str) -> None:
    """Imprime mensaje de éxito."""
    console.print(f"[bold green]✅ {success_msg}[/bold green]")


def print_users_table(users: List[str]) -> None:
    """Imprime tabla de usuarios activos."""
    table = Table(title="Usuarios con Sesiones Activas", show_header=True, header_style="bold magenta")
    table.add_column("Usuario", style="cyan")
    table.add_column("Estado", style="green")

    for user in users:
        table.add_row(user, "Activo")

    console.print(table)


def input_prompt(prompt_text: str = "Tú: ") -> str:
    """Lee entrada del usuario con prompt personalizado."""
    return console.input(f"[bold yellow]{prompt_text}[/bold yellow]")
