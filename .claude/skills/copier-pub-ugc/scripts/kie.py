#!/usr/bin/env python3
"""Kie.ai pour le skill copier-pub-ugc (étapes 6 à 8). ⛔️ Sans --go : affiche le prix et ne dépense RIEN.
Avec --go (seulement après le OK de l'utilisateur dans le chat) : envoie, génère, télécharge, note la dépense.

  python3 kie.py solde
  python3 kie.py image  --prompt "…" --ref plan-01.jpg [--ref produit.jpg] --sortie generation/img-01.png [--go]
  python3 kie.py veo    --prompt "…" --image generation/img-01.png --duree 8 --sortie generation/plan-01.mp4 [--go]
  python3 kie.py avatar --image generation/img-01.png --voix generation/voix-01.mp3 --prompt "…" --sortie … [--go]
  python3 kie.py voix   --texte "…" --voice <id ElevenLabs> --sortie generation/voix.mp3 [--go]
  python3 kie.py levres --video generation/plan-01.mp4 --voix generation/voix-01.mp3 --sortie … [--go]
  python3 kie.py gestes --image generation/images-depart/plan-01.png --video references/clips/original-plan-01.mp4 \\
                        --prompt "…" --sortie generation/videos/plan-01-gestes.mp4 [--go]
      = Kling 3.0 Motion Control en 720p (tout en 720p) : les MÊMES gestes que le clip d'origine,
        faits par la personne de l'image validée. Clip d'origine de 3 à 30 s.

Clé : KIE_API_KEY dans le fichier .env du skill (jamais affichée). Chaque dépense va dans <dossier de sortie>/journal.json
(solde avant / après). Une tâche qui tarde n'est JAMAIS relancée toute seule (elle peut encore aboutir = payer deux fois).
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import argparse
import hashlib
import json
import math
import mimetypes
import re
import sys
import time
import urllib.request
import uuid
from datetime import datetime
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[3]
from chemins import ENV, FF
API = "https://api.kie.ai"
UPLOAD = "https://kieai.redpandaai.co/api/file-stream-upload"
T = json.loads((ICI / "tarifs.json").read_text(encoding="utf-8"))["kie"]
USD = T["usd_par_credit"]


def cle():
    m = re.search(r"^\s*KIE_API_KEY\s*=\s*[\"']?([^\"'\s]+)", ENV.read_text(encoding="utf-8"), re.M) if ENV.exists() else None
    if not m:
        sys.exit(f"Pas de clé Kie : ajouter KIE_API_KEY=… dans {ENV}")
    return m.group(1)


def appel(url, data=None, headers=None):
    h = {"Authorization": f"Bearer {cle()}", **(headers or {})}
    req = urllib.request.Request(url, data=data, headers=h, method="POST" if data is not None else "GET")
    with urllib.request.urlopen(req, timeout=120) as r:
        j = json.loads(r.read().decode())
    if j.get("code", 200) != 200:
        aide = {401: "clé refusée", 402: "crédits insuffisants", 422: "paramètre refusé", 429: "trop de requêtes", 455: "Kie en maintenance"}.get(j.get("code"), "")
        raise SystemExit(f"Kie {j.get('code')} — {j.get('msg')} {('(' + aide + ')') if aide else ''}")
    return j


def solde():
    return float(appel(f"{API}/api/v1/chat/credit")["data"])


def envoyer(chemin):
    p = Path(chemin)
    buf = p.read_bytes()
    nom = hashlib.sha1(buf).hexdigest()[:12] + p.suffix.lower()
    limite = uuid.uuid4().hex
    corps = b""
    for k, v in (("uploadPath", "contenu/copies-ugc"), ("fileName", nom)):
        corps += f"--{limite}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode()
    typ = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
    corps += f"--{limite}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{p.name}\"\r\nContent-Type: {typ}\r\n\r\n".encode() + buf + f"\r\n--{limite}--\r\n".encode()
    j = appel(UPLOAD, corps, {"Content-Type": f"multipart/form-data; boundary={limite}"})
    url = (j.get("data") or {}).get("downloadUrl")
    if not url:
        raise SystemExit(f"envoi sans lien en retour : {p.name}")
    return url


def creer(body):
    tid = (appel(f"{API}/api/v1/jobs/createTask", json.dumps(body).encode(), {"Content-Type": "application/json"}).get("data") or {}).get("taskId")
    if not tid:
        raise SystemExit("tâche créée sans identifiant")
    return tid


def urls_dans(x):
    if isinstance(x, str):
        return [x] if x.startswith("http") else []
    if isinstance(x, dict):
        return [u for v in x.values() for u in urls_dans(v)]
    if isinstance(x, list):
        return [u for v in x for u in urls_dans(v)]
    return []


def attendre(tid):
    t0 = time.time()
    while time.time() - t0 < 25 * 60:
        time.sleep(10)
        d = appel(f"{API}/api/v1/jobs/recordInfo?taskId={tid}")["data"]
        if d.get("state") == "success":
            res = d.get("resultJson")
            res = json.loads(res) if isinstance(res, str) and res else (res or {})
            us = urls_dans(res)
            if not us:
                raise SystemExit("succès annoncé mais aucun fichier renvoyé")
            return us[0], d.get("creditsConsumed")
        if d.get("state") == "fail":
            raise SystemExit(f"échec Kie {d.get('failCode', '')} {d.get('failMsg', '')}")
    raise SystemExit(f"toujours en cours après 25 min (tâche {tid}) — NE PAS relancer, vérifier plus tard")


def journal(sortie, entree):
    p = Path(sortie).parent / "journal.json"
    j = json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
    j.append({"le": datetime.now().isoformat(timespec="seconds"), "outil": "kie.ai", **entree})
    p.write_text(json.dumps(j, ensure_ascii=False, indent=1), encoding="utf-8")


def lancer(a, prevu, corps_fn, quoi):
    print(f"{quoi} : ≈ {prevu} crédits ≈ {prevu * USD:.2f} $" if prevu is not None else f"{quoi} : prix non publié (relevé au premier essai)")
    if not a.go:
        print("Devis seulement (aucune dépense). Ajouter --go après le OK de l'utilisateur.")
        return
    avant = solde()
    body = corps_fn()
    tid = creer(body)
    print("tâche", tid, "lancée…")
    url, cons = attendre(tid)
    Path(a.sortie).parent.mkdir(parents=True, exist_ok=True)
    urllib.request.urlretrieve(url, a.sortie)
    apres = solde()
    journal(a.sortie, {"quoi": quoi, "tache": tid, "fichier": a.sortie, "prevu": prevu, "debite": round(avant - apres, 2),
                       "credits_annonces": cons, "solde_avant": avant, "solde_apres": apres})
    print(f"ok → {a.sortie} · débité {avant - apres:.1f} crédits ({(avant - apres) * USD:.2f} $) · solde {apres:.0f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["solde", "image", "veo", "avatar", "voix", "levres", "gestes", "animer"])
    ap.add_argument("--mode-levres", default="basic", choices=["basic", "lite"])
    ap.add_argument("--prompt", default="")
    ap.add_argument("--ref", action="append", default=[])
    ap.add_argument("--image")
    ap.add_argument("--video")
    ap.add_argument("--voix")
    ap.add_argument("--texte")
    ap.add_argument("--voice", default="EkK5I93UQWFDigLMpZcX")
    ap.add_argument("--duree", type=int, default=8)
    ap.add_argument("--ratio", default="9:16")
    ap.add_argument("--sortie")
    ap.add_argument("--go", action="store_true")
    a = ap.parse_args()

    if a.action == "solde":
        s = solde()
        print(f"Solde Kie : {s:.0f} crédits = {s * USD:.2f} $")
    elif a.action == "image":
        lancer(a, T["image_nano_banana_pro_2k"], lambda: {"model": "nano-banana-pro", "input": {
            "prompt": a.prompt, "image_input": [envoyer(r) for r in a.ref], "aspect_ratio": a.ratio, "resolution": "2K", "output_format": "png"}},
            "image de départ (Nano Banana Pro 2K)")
    elif a.action == "veo":
        n = math.ceil(a.duree / T["veo31_duree_max_s"])
        lancer(a, n * T["veo31_fast_720p_par_video"], lambda: {"model": "veo-3-1", "input": {
            "prompt": a.prompt, "model": "veo3_fast", "aspect_ratio": a.ratio, "resolution": "720p", "duration": min(a.duree, 8),
            **({"image_urls": [envoyer(a.image)], "generation_type": "FIRST_AND_LAST_FRAMES_2_VIDEO"} if a.image else {})}},
            f"vidéo Veo 3.1 Fast {min(a.duree, 8)} s")
    elif a.action == "avatar":
        lancer(a, T.get("kling_avatar_std_par_s"), lambda: {"model": "kling/ai-avatar-standard", "input": {
            "image_url": envoyer(a.image), "audio_url": envoyer(a.voix), "prompt": a.prompt or "Natural talking UGC selfie, small head movements, natural blinking."}},
            "vidéo qui parle (Kling AI Avatar)")
    elif a.action == "voix":
        lancer(a, T.get("elevenlabs_tts_par_1000_caracteres"), lambda: {"model": "elevenlabs/text-to-speech-multilingual-v2", "input": {
            "text": a.texte, "voice": a.voice, "stability": 0.45, "similarity_boost": 0.75, "timestamps": True}},
            f"voix ElevenLabs ({len(a.texte or '')} caractères)")
    elif a.action == "levres":
        import subprocess
        d = float(subprocess.run([f"{FF}/ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.video],
                                 capture_output=True, text=True).stdout or 0)
        dv = float(subprocess.run([f"{FF}/ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.voix],
                                  capture_output=True, text=True).stdout or 0)
        # la vidéo rendue dure autant que la voix (Kie) : la voix doit donc faire la durée du plan (silence ajouté au besoin)
        lancer(a, math.ceil(dv) * T["levres_volcengine_par_s"], lambda: {"model": "volcengine/video-to-video-lip-sync", "input": {
            "mode": a.mode_levres, "video_url": envoyer(a.video), "audio_url": envoyer(a.voix)}},
            f"lèvres recalées Volcengine {a.mode_levres} (vidéo {d:.1f} s, voix {dv:.1f} s)")
    elif a.action == "animer":
        # Kling 3.0 image → vidéo, 720p (std), sans son : plans sans personne entière (gros plan main, produit) que la copie
        # de mouvements refuse (« content includes sensitive information » sur un plan de test)
        lancer(a, a.duree * T["kling30_std_sans_son_par_s"], lambda: {"model": "kling-3.0/video", "input": {
            "prompt": a.prompt, "image_urls": [envoyer(a.image)], "sound": False, "duration": str(a.duree),
            "aspect_ratio": a.ratio, "mode": "std", "multi_shots": False}}, f"image animée Kling 3.0 720p sans son ({a.duree} s)")
    elif a.action == "gestes":
        import subprocess
        d = float(subprocess.run([f"{FF}/ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.video],
                                 capture_output=True, text=True).stdout or 0)
        if d < 3:
            sys.exit(f"clip d'origine trop court ({d:.1f} s) : Kie demande 3 s minimum — prendre 3 s de l'original autour du plan")
        lancer(a, math.ceil(d) * T["kling30_motion_control_720p_par_s"], lambda: {"model": "kling-3.0/motion-control", "input": {
            "prompt": a.prompt, "input_urls": [envoyer(a.image)], "video_urls": [envoyer(a.video)], "mode": "720p",
            "character_orientation": "video"}}, f"mêmes gestes que l'original, Kling 3.0 Motion Control 720p ({d:.1f} s)")


if __name__ == "__main__":
    main()
