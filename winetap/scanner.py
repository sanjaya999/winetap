import psutil

WINE_KEYWORDS = ["wine", "wineserver", "winedevice", "winecfg"]

def is_wine_process(proc):
    try:
        name = proc.name().lower()
        cmdline = " ".join(proc.cmdline()).lower()
        return any(k in name or k in cmdline for k in WINE_KEYWORDS)
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        return False

def scan_wine_processes():
    results = []
    for proc in psutil.process_iter(['pid', 'name', 'cmdline', 'cpu_percent', 'memory_info']):
        if is_wine_process(proc):
            try:
                results.append({
                    "pid": proc.info['pid'],
                    "name": proc.info['name'],
                    "cpu": proc.cpu_percent(interval=0.1),
                    "ram": proc.info['memory_info'].rss,  # bytes
                })
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
    return results

if __name__ == "__main__":
    processes = scan_wine_processes()
    for p in processes:
        print(f"PID: {p['pid']} | NAME: {p['name']} | CPU: {p['cpu']}% | RAM: {p['ram'] / 1024 / 1024:.1f} MB")