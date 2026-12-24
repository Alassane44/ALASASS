#!/usr/bin/env python3
"""Finit une copie faite d'un seul coup par Higgsfield Ad Multiplier (voie Higgsfield du skill copier-pub-ugc). Gratuit.

1. recolle les parties dans l'ordre (une pub de plus de 30 s est copiée en 2 ou 3 morceaux) ;
2. écoute la voix de la copie et écrit les sous-titres mot par mot, dans le style de l'original (sous_titres.py) —
   orthographe : generation/voix/texte-fr.txt s'il existe (le script traduit), sinon ce qui est entendu ;
3. écrit generation/videos/COPIE.mp4 (sous-titrée) et COMPARAISON COMPLETE.mp4 (original | copie).

    python3 finir_copie.py <dossier> generation/videos/partie-1.mp4 [generation/videos/partie-2.mp4 …] [--sans-sous-titres]
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import argparse
import json
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
from decortiquer import FF, transcrire


def ff(*args):
    subprocess.run([f"{FF}/ffmpeg", "-v", "error", "-y", *map(str, args)], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dossier")
    ap.add_argument("parties", nargs="+")
    ap.add_argument("--modele", default="base")
    ap.add_argument("--sans-sous-titres", action="store_true")
    a = ap.parse_args()
    d = Path(a.dossier)
    v = d / "generation/videos"
    vx = d / "generation/voix"
    v.mkdir(parents=True, exist_ok=True)
    vx.mkdir(parents=True, exist_ok=True)

    # 1. les parties recollées, au même format
    brut = v / "COPIE-sans-sous-titres.mp4"
    entrees, f = [], []
    for k, p in enumerate(a.parties):
        entrees += ["-i", str(d / p if not Path(p).is_absolute() and (d / p).exists() else p)]
        f.append(f"[{k}:v]scale=720:1280,setsar=1,fps=30[v{k}];[{k}:a]aresample=44100,aformat=channel_layouts=mono[a{k}]")
    n = len(a.parties)
    f.append("".join(f"[v{k}][a{k}]" for k in range(n)) + f"concat=n={n}:v=1:a=1[v][a]")
    ff(*entrees, "-filter_complex", ";".join(f), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "20",
       "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", brut)

    copie = v / "COPIE.mp4"
    if a.sans_sous_titres:
        brut.replace(copie)
    else:
        # 2. les mots de la copie, avec leurs horaires → sous-titres
        print("j'écoute la copie pour les sous-titres…", flush=True)
        wav = vx / "copie-16k.wav"
        ff("-i", brut, "-ac", "1", "-ar", "16000", "-vn", wav)
        mots = transcrire(wav, 0, a.modele)["mots"]
        wav.unlink()
        (vx / "mots-voix-fr.json").write_text(json.dumps(mots, ensure_ascii=False, indent=1), encoding="utf-8")
        texte = vx / "texte-fr.txt"
        if not texte.exists():
            texte.write_text(" ".join(m["mot"] for m in mots) + "\n", encoding="utf-8")
        ass = d / "generation/sous-titres.ass"
        subprocess.run([sys.executable, str(ICI / "sous_titres.py"), str(d), "--mots", str(vx / "mots-voix-fr.json"),
                        "--sortie", str(ass)], check=True, capture_output=True)
        ff("-i", brut, "-vf", f"ass={ass}", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "copy", copie)

    # 3. la comparaison avec l'original
    dur = float(subprocess.run([f"{FF}/ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(copie)],
                               capture_output=True, text=True).stdout)
    ff("-i", d / "original.mp4", "-i", copie, "-filter_complex",
       f"[0:v]scale=540:960,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=30,trim=0:{dur:.2f}[x];"
       f"[1:v]scale=540:960,setsar=1,fps=30[y];[x][y]hstack=inputs=2[v]",
       "-map", "[v]", "-map", "1:a", "-c:v", "libx264", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
       "-shortest", v / "COMPARAISON COMPLETE.mp4")
    print(f"ok → {copie} ({dur:.1f} s) · {v / 'COMPARAISON COMPLETE.mp4'}")


if __name__ == "__main__":
    main()
