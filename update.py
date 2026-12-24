"""Récupère les km de chacun via son lien de partage StatsHunters.
Lit la variable LIENS (une ligne par personne : Nom=https://www.statshunters.com/share/xxxx).
Usage : python update.py          -> met à jour site/data.json
        python update.py 2026     -> affiche seulement les totaux 2026 (vérification)
"""
import json, os, re, sys, time, urllib.request
from datetime import datetime, timezone
from pathlib import Path

SITE = Path(__file__).parent / "site"
BASE = os.environ.get("STATSHUNTERS_BASE", "https://www.statshunters.com")
COURSE = {"Run", "TrailRun", "VirtualRun"}
VELO = {"Ride", "GravelRide", "MountainBikeRide", "VirtualRide"}  # vélo électrique exclu


def lire_liens():
    liens = {}
    for ligne in os.environ.get("LIENS", "").splitlines():
        if "=" in ligne:
            nom, url = ligne.split("=", 1)
            m = re.search(r"statshunters\.com/share/(\w+)", url)
            if m:
                liens[nom.strip()] = m.group(1)
    return liens


def page(code, n):
    req = urllib.request.Request(f"{BASE}/share/{code}/api/activities?page={n}",
                                 headers={"User-Agent": "defi-2027", "Accept": "application/json"})
    for essai in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)["activities"]
        except Exception:
            if essai == 2:
                raise
            time.sleep(3)


def totaux(code, annee):
    vus, course, velo = set(), 0.0, 0.0
    for n in range(1, 101):
        acts = page(code, n)
        nouvelles = [a for a in acts if a["id"] not in vus]
        if not nouvelles:
            break
        for a in nouvelles:
            vus.add(a["id"])
            if not str(a["date"]).startswith(str(annee)):
                continue
            km = float(a["distance"] or 0) / 1000  # distance en mètres
            if a["type"] in COURSE:
                course += km
            elif a["type"] in VELO:
                velo += km
    return {"course": round(course, 1), "velo": round(velo, 1)}


def main():
    config = json.loads((SITE / "config.json").read_text(encoding="utf-8"))
    verif = len(sys.argv) > 1 and bool(sys.argv[1])
    annee = int(sys.argv[1]) if verif else config["annee"]
    data = json.loads((SITE / "data.json").read_text(encoding="utf-8"))
    liens, erreurs = lire_liens(), 0
    for p in config["participants"]:
        nom = p["nom"]
        if nom not in liens:
            print(f"{nom} : lien absent ou mal écrit"); erreurs += 1; continue
        try:
            t = totaux(liens[nom], annee)
        except Exception as e:  # jamais le lien dans les logs ; anciens totaux conservés
            print(f"{nom} : échec ({type(e).__name__} {getattr(e, 'code', '')})"); erreurs += 1; continue
        print(f"{nom} {annee} : course {t['course']} km, vélo {t['velo']} km")
        data["totaux"][nom] = {**t, "maj": datetime.now(timezone.utc).isoformat(timespec="minutes")}
    if not verif:
        data["maj"] = datetime.now(timezone.utc).isoformat(timespec="minutes")
        data["annee"] = annee
        (SITE / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    if erreurs == len(config["participants"]):
        sys.exit("Aucun total récupéré.")


if __name__ == "__main__":
    main()
