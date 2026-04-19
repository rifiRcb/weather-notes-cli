from rich.console import Console
from rich.table import Table

console = Console()


def show_title():
    console.print("\n[bold blue]=== Weather Notes CLI ===[/bold blue]")


def show_notes(notes):
    if not notes:
        console.print("[yellow]Aucune note météo disponible.[/yellow]")
        return

    table = Table(title="Notes météo")
    table.add_column("Ville")
    table.add_column("Température")
    table.add_column("Commentaire")

    for note in notes:
        table.add_row(note["city"], f'{note["temperature"]}°C', note["comment"])

    console.print(table)


def show_average(avg):
    console.print(f"[green]Température moyenne : {avg:.1f}°C[/green]")


def show_hot_cities(cities):
    if not cities:
        console.print("[yellow]Aucune ville chaude trouvée.[/yellow]")
        return

    console.print("[bold]Villes chaudes :[/bold]")
    for city in cities:
        console.print(f"- {city}")


def show_message(message):
    console.print(f"[cyan]{message}[/cyan]")
