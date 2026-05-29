import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = BASE_DIR / "templates"
OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", "/tmp/automacao-consultorio"))
APP_TOKEN = os.getenv("APP_TOKEN", "dev-token-change-me")
