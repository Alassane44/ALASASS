#!/usr/bin/env python3
"""Monte le best-of d'une pub trop longue (étape 3 bis du skill copier-pub-ugc), avec le son d'origine. Gratuit.

Seulement s'il le demande (par défaut on refait la vidéo entière). Lit <dossier>/decoupe.json :
  {"source": "copies-ugc/<dossier de la pub complète>/original.mp4",
   "passages": [
     {"de": 0.0, "a": 3.74, "dit": "…"},                                   ← son ET image pris au même endroit
     {"de": 17.48, "a": 33.6, "video": [[16.65, 20.2], [21.03, 33.6]], "dit": "…"},
     …]}
« video » (facultatif, pub en voix off) : l'image peut être prise un peu à côté du son, pour ne pas commencer sur un
bout de plan de moins d'une seconde ou pour sauter un plan éclair. La somme des morceaux = la durée du passage.
Coupes du son sur les horaires des mots (analyse/script.json de la pub complète), fondus de 35 ms aux raccords.
Écrit <dossier>/original.mp4 : c'est lui qu'on repasse ensuite dans decortiquer.py (--seuil 0.08).

    python3 monter_bestof.py <dossier>
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import json
import subprocess
import sys
from pathlib import Path

from chemins import FF
RACINE = Path.cwd()   # le dossier de travail, là où est copies-ugc/
FONDU = 0.035


def main():
    d = Path(sys.argv[1])
    dec = json.loads((d / "decoupe.json").read_text(encoding="utf-8"))
    source = RACINE / dec["source"]
    entrees, filtres, va, aa = [], [], [], []
    for k, p in enumerate(dec["passages"]):
        duree = p["a"] - p["de"]
        morceaux = p.get("video") or [[p["de"], p["a"]]]
        total = sum(y - x for x, y in morceaux)
        if abs(total - duree) > 0.04:
            sys.exit(f"passage {k + 1} : image {total:.2f} s ≠ son {duree:.2f} s")
        for x, y in morceaux:   # une entrée par morceau d'image (recherche précise à l'image près)
            n = len(entrees) // 6
            entrees += ["-ss", f"{x:.3f}", "-t", f"{y - x:.3f}", "-i", str(source)]
            filtres.append(f"[{n}:v]setpts=PTS-STARTPTS,fps=30,setsar=1[v{n}]")
            va.append(f"[v{n}]")
        n = len(entrees) // 6
        entrees += ["-ss", f"{p['de']:.3f}", "-t", f"{duree:.3f}", "-i", str(source)]
        filtres.append(f"[{n}:a]asetpts=PTS-STARTPTS,afade=t=in:d={FONDU},afade=t=out:st={duree - FONDU:.3f}:d={FONDU}[a{k}]")
        aa.append(f"[a{k}]")
    filtres.append("".join(va) + f"concat=n={len(va)}:v=1:a=0[v]")
    filtres.append("".join(aa) + f"concat=n={len(aa)}:v=0:a=1[a]")
    sortie = d / "original.mp4"
    subprocess.run([f"{FF}/ffmpeg", "-v", "error", "-y", *entrees, "-filter_complex", ";".join(filtres),
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", str(sortie)], check=True)
    dur = float(subprocess.run([f"{FF}/ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                str(sortie)], capture_output=True, text=True).stdout)
    print(f"ok → {sortie} ({dur:.2f} s, {len(dec['passages'])} passages)")


if __name__ == "__main__":
    main()
