import sys
from pathlib import Path

PROJE_DIZINI = Path(__file__).resolve().parents[1]
KAYNAK_DIZINI = PROJE_DIZINI / "src"

sys.path.insert(0, str(KAYNAK_DIZINI))
