#!/usr/bin/env python3
"""Les voix ElevenLabs en direct (étape 7 du skill copier-pub-ugc).

Les voix des catalogues Higgsfield et
Kie.ai sont toutes des voix anglaises (vérifié en transcrivant leurs extraits) : en français, elles ont un accent
(canadien). La bibliothèque ElevenLabs, elle, a des voix NÉES dans la langue voulue (français de France, etc.).

Il faut la clé ElevenLabs dans le fichier .env du skill (ELEVENLABS_API_KEY=…), collée par l'utilisateur. Jamais affichée.
Prix : 1 crédit ElevenLabs par caractère (Multilingual v2) ; 30 s de pub ≈ 600 caractères.

    python3 elevenlabs.py solde
    python3 elevenlabs.py chercher --langue fr --sexe female [--age middle_aged] [--accent standard] --sortie <dossier>
        → télécharge les extraits gratuits des voix trouvées dans <dossier> + voix.json (puis voix_proches.py pour classer)
    python3 elevenlabs.py ajouter --public <public_owner_id> --voice <voice_id> --nom "Voix de la pub"
        → met la voix de la bibliothèque dans « Mes voix » (obligatoire avant de l'utiliser par l'API)
    python3 elevenlabs.py dire --voice <voice_id> --texte "…" --sortie voix.mp3 [--go]
    python3 elevenlabs.py dialogue --json dialogue.json --sortie voix.mp3 [--go]
        dialogue.json = [{"voice_id": "…", "text": "…"}, …] (2 voix ou plus, une seule génération, modèle eleven_v3)
Sans --go : affiche seulement le nombre de caractères (= crédits) et ne dépense rien.
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import argparse
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[3]
from chemins import ENV
API = "https://api.elevenlabs.io"


def cle():
    for ligne in (ENV.read_text(encoding="utf-8").splitlines() if ENV.exists() else []):
        if ligne.startswith("ELEVENLABS_API_KEY="):
            v = ligne.split("=", 1)[1].strip().strip('"').strip("'")
            if v:
                return v
    sys.exit("Pas de clé ElevenLabs : il faut ajouter ELEVENLABS_API_KEY=… dans le fichier .env du skill.")


def appel(chemin, methode="GET", corps=None, binaire=False):
    req = urllib.request.Request(API + chemin, method=methode, headers={"xi-api-key": cle(), "Content-Type": "application/json",
                                                                        "User-Agent": "Mozilla/5.0"})
    data = json.dumps(corps).encode() if corps is not None else None
    with urllib.request.urlopen(req, data=data, timeout=180) as r:
        b = r.read()
    return b if binaire else json.loads(b)


def telecharger(url, sortie):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        Path(sortie).write_bytes(r.read())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["solde", "chercher", "ajouter", "dire", "dialogue"])
    ap.add_argument("--langue", default="fr")
    ap.add_argument("--sexe")
    ap.add_argument("--age")
    ap.add_argument("--accent")
    ap.add_argument("--nb", type=int, default=60)
    ap.add_argument("--public")
    ap.add_argument("--voice")
    ap.add_argument("--nom")
    ap.add_argument("--texte")
    ap.add_argument("--json")
    ap.add_argument("--modele", default=None)
    ap.add_argument("--sortie")
    ap.add_argument("--go", action="store_true")
    a = ap.parse_args()

    if a.action == "solde":
        s = appel("/v1/user/subscription")
        print(f"Plan {s.get('tier')} · {s.get('character_count')} / {s.get('character_limit')} crédits utilisés ce mois-ci")

    elif a.action == "chercher":
        q = {"page_size": 100, "language": a.langue}
        for k, v in (("gender", a.sexe), ("age", a.age), ("accent", a.accent)):
            if v:
                q[k] = v
        voix, page = [], 0
        while len(voix) < a.nb:
            q["page"] = page
            d = appel("/v1/shared-voices?" + urllib.parse.urlencode(q))
            voix += d.get("voices", [])
            if not d.get("has_more"):
                break
            page += 1
        voix = voix[: a.nb]
        out = Path(a.sortie)
        out.mkdir(parents=True, exist_ok=True)
        garde = []
        for v in voix:
            # l'extrait dans la bonne langue (verified_languages), sinon l'extrait principal
            url = next((x.get("preview_url") for x in v.get("verified_languages") or [] if x.get("language") == a.langue
                        and x.get("preview_url")), None) or v.get("preview_url")
            if not url:
                continue
            nom = "".join(c for c in v["name"] if c.isalnum() or c in " -_")[:40].strip().replace(" ", "_")
            try:
                telecharger(url, out / f"{nom}.mp3")
            except Exception:
                continue
            garde.append({"nom": nom, "voice_id": v["voice_id"], "public_owner_id": v.get("public_owner_id"), "accent": v.get("accent"),
                          "age": v.get("age"), "description": v.get("description"), "usage_1an": v.get("usage_character_count_1y")})
        (out / "voix.json").write_text(json.dumps(garde, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{len(garde)} voix téléchargées dans {out} (extraits gratuits)")

    elif a.action == "ajouter":
        r = appel(f"/v1/voices/add/{a.public}/{a.voice}", "POST", {"new_name": a.nom or "copie-ugc"})
        print("voix ajoutée :", r.get("voice_id"))

    elif a.action in ("dire", "dialogue"):
        if a.action == "dire":
            n = len(a.texte or "")
            corps = {"text": a.texte, "model_id": a.modele or "eleven_multilingual_v2",
                     "voice_settings": {"stability": 0.4, "similarity_boost": 0.8, "style": 0.3}}
            chemin = f"/v1/text-to-speech/{a.voice}?output_format=mp3_44100_128"
        else:
            tours = json.loads(Path(a.json).read_text(encoding="utf-8"))
            n = sum(len(t["text"]) for t in tours)
            corps = {"inputs": [{"text": t["text"], "voice_id": t["voice_id"]} for t in tours], "model_id": a.modele or "eleven_v3"}
            chemin = "/v1/text-to-dialogue?output_format=mp3_44100_128"
        print(f"{n} caractères ≈ {n} crédits ElevenLabs")
        if not a.go:
            print("(rien de lancé : ajouter --go après son OK)")
            return
        Path(a.sortie).write_bytes(appel(chemin, "POST", corps, binaire=True))
        print("écrit :", a.sortie)


if __name__ == "__main__":
    main()
