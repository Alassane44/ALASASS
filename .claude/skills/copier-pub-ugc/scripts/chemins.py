"""Où sont les outils sur ton ordinateur. Rien à modifier : ffmpeg est trouvé tout seul, tes clés vont dans le fichier
.env à la racine du skill (KIE_API_KEY=…, ELEVENLABS_API_KEY=…), jamais ailleurs."""
import os
import shutil
import subprocess
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
# lancé avec un autre Python que celui du skill (créé par installer.py) : on se relance avec le bon, qui a les modules
_VENV = SKILL / ".venv"
_PY = _VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
if _PY.exists() and Path(sys.prefix).resolve() != _VENV.resolve() and not os.environ.get("COPIER_UGC_RELANCE"):
    os.environ["COPIER_UGC_RELANCE"] = "1"
    sys.exit(subprocess.call([str(_PY), *sys.argv]))
FF = os.path.dirname(shutil.which("ffmpeg") or "/opt/homebrew/bin/ffmpeg")
ENV = SKILL / ".env"
MODELES = SKILL / "modeles"      # le modèle de transcription, téléchargé au premier lancement (≈ 500 Mo)
PY = sys.executable
