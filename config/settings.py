
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

STORAGE_DIR = PROJECT_ROOT / "storage"

UPLOAD_DIR = STORAGE_DIR / "uploads"
BRONZE_DIR = STORAGE_DIR / "bronze"
SILVER_DIR = STORAGE_DIR / "silver"
GOLD_DIR = STORAGE_DIR / "gold"
EXPORT_DIR = STORAGE_DIR / "exports"
