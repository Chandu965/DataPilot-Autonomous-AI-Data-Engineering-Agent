
from config.settings import (
    PROJECT_ROOT,
    STORAGE_DIR,
    BRONZE_DIR,
    SILVER_DIR,
    GOLD_DIR,
)


def test_project_root_exists():
    assert PROJECT_ROOT.exists()


def test_storage_directory_exists():
    assert STORAGE_DIR.exists()


def test_medallion_directories_exist():
    assert BRONZE_DIR.exists()
    assert SILVER_DIR.exists()
    assert GOLD_DIR.exists()
