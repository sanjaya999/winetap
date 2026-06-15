import argparse
from winetap.display import live_display, display_processes
from winetap.scanner import scan_wine_processes
from rich.console import Console

console = Console()

def main():
    parser = argparse.ArgumentParser(
        prog="winetap",
        description="Monitor Wine/Proton processes - CPU and RAM usage"
    )

    parser.add_argument(
        "--interval",
        type=int,
        default=2,
        help="Refresh interval in seconds (default: 2)"
    )

    parser.add_argument(
        "--once",
        action="store_true",
        help="Run once and exit instead of live updating"
    )

    args = parser.parse_args()

    if args.once:
        processes = scan_wine_processes()
        table = display_processes(processes)
        console.print(table)
    else:
        live_display(interval=args.interval)

if __name__ == "__main__":
    main()