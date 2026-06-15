# 🍷 winetap

Monitor Wine and Proton process metrics (CPU & RAM) from your terminal — in real time.

Built for Linux gamers who want visibility into what Wine is doing under the hood.

## Features

- Live updating table of all Wine/Proton processes
- CPU and RAM usage per process
- Works with Wine, Proton, Lutris, and Bottles
- Lightweight — reads directly from `/proc`

## Installation

**Requirements:** Python 3.8+, pipx

```bash
pipx install git+https://github.com/sanjaya999/winetap
```

## Usage

```bash
# live monitor (default, refreshes every 2 seconds)
winetap

# run once and exit
winetap --once

# custom refresh interval
winetap --interval 5
```

## How it works

winetap reads process information directly from the Linux `/proc` filesystem — the same way `htop` and `top` work. It filters for Wine and Proton processes and displays their CPU and RAM usage in a live terminal table.

## Project structure

```
winetap/
├── winetap/
│   ├── scanner.py   # finds Wine processes via /proc
│   ├── display.py   # renders live table using rich
│   └── cli.py       # entry point, argument parsing
└── pyproject.toml
```

## Roadmap

- [ ] Per-game labels (detect game name )
- Web Page


## License

MIT