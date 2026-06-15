from rich.console import Console
from rich.table import Table
from rich.live import Live
from winetap.scanner import scan_wine_processes
import time

console = Console()

def display_processes(processes):
    table = Table(title="WineTap - Wine Process Monitor")
    table.add_column("PID", style="cyan")
    table.add_column("NAME", style="green")
    table.add_column("CPU %", style="yellow")
    table.add_column("RAM", style="magenta")

    for p in processes:
        table.add_row(
            str(p['pid']),
            p['name'],
            f"{p['cpu']}%",
            f"{p['ram'] / 1024 / 1024:.1f} MB"
        )

    return table

def live_display(interval=2):
    with Live(refresh_per_second=1) as live:
        while True:
            processes = scan_wine_processes()
            table = display_processes(processes)
            live.update(table)
            time.sleep(interval)

if __name__ == "__main__":
    live_display()