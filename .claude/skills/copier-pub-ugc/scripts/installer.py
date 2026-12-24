#!/usr/bin/env python3
"""Installe tout ce qu'il faut au skill copier-pub-ugc, une seule fois. Gratuit. Mac et Windows.

- crée le Python du skill (<skill>/.venv) et y installe faster-whisper, numpy, pillow (+ pyobjc-framework-Vision sur Mac) :
  rien n'est installé ailleurs sur l'ordinateur, et ça marche même quand « pip install » est refusé ;
- vérifie ffmpeg (couper et monter les vidéos) et dit comment l'installer s'il manque ;
- crée le fichier <skill>/.env où l'utilisateur colle ses clés (jamais affichées).
Ensuite, les commandes « python3 <skill>/scripts/… » utilisent toutes seules le Python du skill.

    Mac :      python3 ~/.claude/skills/copier-pub-ugc/scripts/installer.py
    Windows :  py %USERPROFILE%\\.claude\\skills\\copier-pub-ugc\\scripts\\installer.py
"""
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
VENV = SKILL / ".venv"
PY = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
MAC = platform.system() == "Darwin"


def etape(texte):
    print(f"\n▶ {texte}", flush=True)


def main():
    if sys.version_info < (3, 9):
        sys.exit("Python 3.9 ou plus récent est nécessaire : python.org/downloads")
    etape("Le Python du skill")
    if not PY.exists():
        subprocess.run([sys.executable, "-m", "venv", str(VENV)], check=True)
    subprocess.run([str(PY), "-m", "pip", "install", "-q", "--upgrade", "pip"], check=False)
    modules = ["faster-whisper", "numpy", "pillow"] + (["pyobjc-framework-Vision"] if MAC else [])
    etape("Les modules : " + ", ".join(modules) + " (1 à 3 min)")
    subprocess.run([str(PY), "-m", "pip", "install", "-q", *modules], check=True)
    subprocess.run([str(PY), "-c", "import faster_whisper, numpy, PIL"], check=True)
    print("✅ modules installés")

    etape("ffmpeg (couper et monter les vidéos)")
    ff = shutil.which("ffmpeg")
    if ff:
        print(f"✅ ffmpeg trouvé : {ff}")
    elif MAC:
        print("❌ ffmpeg manque. Sur Mac : installer Homebrew (brew.sh) puis lancer : brew install ffmpeg")
    else:
        print("❌ ffmpeg manque. Sur Windows, dans le Terminal : winget install Gyan.FFmpeg  — puis redémarrer l'appli Claude")

    etape("Le fichier des clés")
    env = SKILL / ".env"
    if not env.exists():
        env.write_text("KIE_API_KEY=\nELEVENLABS_API_KEY=\n", encoding="utf-8")
    remplies = [l.split("=", 1)[0] for l in env.read_text(encoding="utf-8").splitlines() if "=" in l and l.split("=", 1)[1].strip()]
    print(f"{env}")
    for nom, role in (("ELEVENLABS_API_KEY", "seulement pour la voie Kie.ai : la voix (sinon le .mp3 fait sur elevenlabs.io)"),
                      ("KIE_API_KEY", "seulement pour la voie Kie.ai (option)")):
        print(f"  {nom} : {'✅ remplie' if nom in remplies else '⬜ à coller'} — {role}")
    print("Higgsfield : à brancher dans l'appli Claude (Réglages → Connecteurs → Higgsfield), offre Pro minimum.")
    print("\nFini." + ("" if ff else " Il reste ffmpeg à installer (voir plus haut)."))


if __name__ == "__main__":
    main()
