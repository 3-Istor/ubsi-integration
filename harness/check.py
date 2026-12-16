"""Harnais de vérification du modèle d'architecture (fitness functions).

Chaque règle vient d'un principe du cours « Principes & patterns d'intégration ».
Usage : python -m harness.check [--strict]   (--strict : les warnings deviennent des erreurs)
"""
from __future__ import annotations
import sys, pathlib, yaml
from dataclasses import dataclass

ROOT = pathlib.Path(__file__).resolve().parent.parent
TARGET = "S3"

@dataclass
class Finding:
    level: str   # error | warning
    rule: str
    msg: str
    def __str__(self): return f"[{self.level.upper():7}] {self.rule}: {self.msg}"

def load(root: pathlib.Path = ROOT) -> dict:
    m = {}
    for f in ("states", "applications", "flows", "data-objects", "functions"):
        m.update(yaml.safe_load((root / "model" / f"{f}.yaml").read_text(encoding="utf-8")))
    return m

def check(m: dict) -> list[Finding]:
    out: list[Finding] = []
    states = [s["id"] for s in m["states"]]
    apps = {a["id"]: a for a in m["applications"]}
    E = lambda r, s: out.append(Finding("error", r, s))
    W = lambda r, s: out.append(Finding("warning", r, s))

    ids = [f["id"] for f in m["flows"]]
    for d in {i for i in ids if ids.count(i) > 1}:
        E("R0-unique-id", f"flux {d} défini plusieurs fois")

    for f in m["flows"]:
        fid = f["id"]
        for end in (f["from"], f["to"]):
            if end not in apps:
                E("R1-ends-exist", f"{fid} : brique inconnue « {end} »")
        for s in f["states"]:
            if s not in states:
                E("R1-ends-exist", f"{fid} : état inconnu {s}")
            for end in (f["from"], f["to"]):
                if end in apps and s not in apps[end]["states"]:
                    E("R1-ends-exist", f"{fid} actif en {s} mais « {end} » n'existe pas en {s}")
        # Principe : « un flux n'est pas un trait » → données + techno obligatoires
        if not f.get("data") or not f.get("tech"):
            E("R2-flow-described", f"{fid} : données ou techno manquantes")
        # Principe : « pas d'accès direct aux données d'une application »
        if f["mode"] == "direct-db" and TARGET in f["states"]:
            E("R3-no-direct-db", f"{fid} : accès direct en base dans la cible")
        # Principe : « no bad mix » → pas de synchrone sur Kafka, pas d'async sur Apigee
        if (f["tech"] == "kafka" and f["mode"] != "async") or (f["tech"] == "apigee" and f["mode"] != "sync"):
            E("R4-no-bad-mix", f"{fid} : {f['tech']} utilisé en mode {f['mode']}")
        # Principe : « justifier vos patterns », « un business owner pour chaque traitement »
        if not f.get("pattern"):
            W("W1-pattern", f"{fid} ({f['from']}→{f['to']}) : pattern non renseigné")
        if not f.get("owner"):
            W("W2-owner", f"{fid} : pas de business owner")

    # Principe : « un seul maître écrivain de la donnée »
    for d in m["data_objects"]:
        ms = d.get("target_master_ids") or []
        if not ms:
            W("W3-master", f"« {d['object']} » : aucun maître cible identifié")
        elif len(ms) > 1 and not d.get("master_split"):
            E("R5-single-master", f"« {d['object']} » : {len(ms)} maîtres ({', '.join(ms)}) sans règle de partage")
        for a in ms:
            if a not in apps:
                E("R5-single-master", f"« {d['object']} » : maître inconnu « {a} »")
            elif TARGET not in apps[a]["states"]:
                E("R5-single-master", f"« {d['object']} » : maître « {a} » absent de la cible")

    # État stable : pas de brique isolée
    for s in states:
        live = {a for a, v in apps.items() if s in v["states"]}
        linked = {e for f in m["flows"] if s in f["states"] for e in (f["from"], f["to"])}
        for a in sorted(live - linked):
            E("R6-no-orphan", f"{s} : « {a} » n'échange avec personne")
    return out

def main(argv=None) -> int:
    argv = argv or sys.argv[1:]
    res = check(load())
    errs = [r for r in res if r.level == "error" or "--strict" in argv]
    for r in res: print(r)
    n_e = sum(r.level == "error" for r in res); n_w = len(res) - n_e
    print(f"\n{n_e} erreur(s), {n_w} warning(s)")
    return 1 if errs else 0

if __name__ == "__main__":
    sys.exit(main())
