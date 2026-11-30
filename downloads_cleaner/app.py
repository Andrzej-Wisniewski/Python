from pathlib import Path
from datetime import datetime

LOG_FILE = Path("/Users/andrzejwisniewski/Cron/downloads_cleaner/sorter.log")

def write_log(level: str, message: str) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d-%H-%M")
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with LOG_FILE.open(mode="a", encoding="utf-8") as log_file:
        log_file.write(f"[{timestamp}] [{level}] {message}\n")


CATEGORIES = {
    "Dokumenty": [
        ".pdf", ".doc", ".docx", ".xls", ".xlsx", ".xlsm",
        ".ppt", ".pptx", ".txt", ".rtf", ".odt", ".ods", ".csv",
    ],
    "Obrazy": [
        ".jpg", ".jpeg", ".png", ".gif", ".webp", ".heic", ".svg", ".bmp", ".tiff",
    ],
    "Wideo": [
        ".mp4", ".mov", ".mkv", ".avi", ".webm",
    ],
    "Audio": [
        ".mp3", ".wav", ".m4a", ".flac", ".aac", ".ogg",
    ],
    "Archiwum": [
        ".zip", ".rar", ".7z", ".tar", ".gz", ".tgz", ".dmg", ".iso",
    ],
    "Kod": [
        ".py", ".js", ".ts", ".jsx", ".tsx", ".html", ".css",
        ".json", ".xml", ".yaml", ".yml", ".md", ".sql", ".sh",
    ],
    "Instalki": [
        ".pkg", ".exe", ".msi",
    ],
}


for item in Path('/Users/andrzejwisniewski/Downloads').iterdir():
    if item.is_file():
        try:
            ext = item.suffix.lower()
            chosen_category = "Inne"

            for category, extensions in CATEGORIES.items():
                if ext in extensions:
                    chosen_category = category
                    break

            base_target = Path("/Users/andrzejwisniewski/Documents/")
            
            target_dir = base_target/chosen_category
            target_dir.mkdir(parents=True, exist_ok=True)
            target_file = target_dir/item.name

            if target_file.exists():
                timestamp = datetime.now().strftime("%Y-%m-%d-%H-%M")
                item_name = f"{item.stem}_{timestamp}{item.suffix}"
                target_file = target_dir / item_name
                write_log("INFO", f"Konflikt nazwy dla '{item.name}' -> wykorzystano '{item_name}'")
            
            item.rename(target_file)
            write_log("INFO", f"Przeniesiono '{item.name}' do '{target_file}'")
            
        except OSError as err:
            write_log("ERROR", f"Nie udało się przenieść '{item.name}': {err}")

        