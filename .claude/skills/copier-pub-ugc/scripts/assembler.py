#!/usr/bin/env python3
"""Assemble la copie à partir des plans validés (étape 9 du skill copier-pub-ugc). Gratuit.

Lit <dossier>/generation/montage.json :
  {"voix": "generation/voix/voix-fr-….mp3",
   "segments": [
     {"video": "generation/videos/plan-01-final.mp4", "duree": 2.70, "son": "voix", "de": 0.00},   ← tranche de la voix complète
     {"video": "generation/videos/plan-09-final.mp4", "duree": 1.60, "son": "clip"},              ← le son du clip (lèvres calées)
     …],
   "sous_titres": "generation/sous-titres.ass"}                                                  ← facultatif (sous_titres.py)
Chaque plan est coupé à sa durée (on garde la marge en réserve pour recouper), le son suit son image.
Écrit generation/videos/COPIE.mp4 et COMPARAISON COMPLETE.mp4 (original | copie, côte à côte).

    python3 assembler.py <dossier>
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import json
import subprocess
import sys
from pathlib import Path

from chemins import FF


def main():
    d = Path(sys.argv[1])
    m = json.loads((d / "generation/montage.json").read_text(encoding="utf-8"))
    entrees, filtres, paires = [], [], []
    for k, s in enumerate(m["segments"]):
        entrees += ["-i", str(d / s["video"])]
        filtres.append(f"[{k}:v]tpad=stop_mode=clone:stop_duration=5,trim=0:{s['duree']:.3f},setpts=PTS-STARTPTS,scale=720:1280,setsar=1,fps=30[v{k}]")
    iv = len(m["segments"])
    entrees += ["-i", str(d / m["voix"])]
    for k, s in enumerate(m["segments"]):
        fin = f",afade=t=out:st={max(0, s['duree'] - 0.12):.3f}:d=0.12" if k == len(m["segments"]) - 1 else ""
        if s["son"] == "voix":
            filtres.append(f"[{iv}:a]atrim={s['de']:.3f}:{s['de'] + s['duree']:.3f},asetpts=PTS-STARTPTS,aresample=44100,"
                           f"aformat=channel_layouts=mono,apad,atrim=0:{s['duree']:.3f}{fin}[a{k}]")
        elif s["son"] == "silence":   # plan sans parole : un blanc de la durée du plan
            filtres.append(f"anullsrc=r=44100:cl=mono,atrim=0:{s['duree']:.3f}{fin}[a{k}]")
        else:
            filtres.append(f"[{k}:a]aresample=44100,aformat=channel_layouts=mono,apad,atrim=0:{s['duree']:.3f},asetpts=PTS-STARTPTS{fin}[a{k}]")
        paires.append(f"[v{k}][a{k}]")
    if m.get("sous_titres") and (d / m["sous_titres"]).exists():   # sous-titres mot par mot (sous_titres.py), brûlés sur la copie montée
        filtres.append("".join(paires) + f"concat=n={len(m['segments'])}:v=1:a=1[vc][a]")
        filtres.append(f"[vc]ass={d / m['sous_titres']}[v]")
    else:
        filtres.append("".join(paires) + f"concat=n={len(m['segments'])}:v=1:a=1[v][a]")
    copie = d / "generation/videos/COPIE.mp4"
    subprocess.run([f"{FF}/ffmpeg", "-v", "error", "-y", *entrees, "-filter_complex", ";".join(filtres), "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", str(copie)], check=True)
    dur = float(subprocess.run([f"{FF}/ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(copie)],
                               capture_output=True, text=True).stdout)
    comp = d / "generation/videos/COMPARAISON COMPLETE.mp4"
    D = max(dur, 30)
    subprocess.run([f"{FF}/ffmpeg", "-v", "error", "-y", "-i", str(d / "original.mp4"), "-i", str(copie), "-filter_complex",
                    f"[0:v]scale=540:960,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=5,trim=0:{D:.2f}[a];"
                    f"[1:v]scale=540:960,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=5,trim=0:{D:.2f}[b];"
                    f"[a][b]hstack=inputs=2[v];[1:a]apad,atrim=0:{D:.2f}[au]",
                    "-map", "[v]", "-map", "[au]", "-c:v", "libx264", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                    str(comp)], check=True)
    print(f"ok → {copie} ({dur:.1f} s) · {comp}")


if __name__ == "__main__":
    main()
