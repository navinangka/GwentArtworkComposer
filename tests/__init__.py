import sys
from pathlib import Path

# Lets `python -m unittest` from the repository root import the package from src/ without installing it.
_SRC = str(Path(__file__).resolve().parents[1] / "src")
if _SRC not in sys.path:
    sys.path.insert(0, _SRC)
