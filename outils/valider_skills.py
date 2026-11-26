#!/usr/bin/env python3
"""Valide chaque skill d'un dossier selon la spécification Agent Skills (agentskills.io).

Usage : python outils/valider_skills.py skills
Vérifie : présence de SKILL.md, en-tête YAML, règles du champ name (1 à 64 caractères,
minuscules, chiffres et tirets, pas de tiret au début, à la fin ou doublé, égal au nom
du dossier), description de 1 à 1024 caractères, compatibility de 500 caractères au plus,
metadata en paires de chaînes, corps de moins de 500 lignes.
Dépendance : PyYAML.
"""
import pathlib
import re
import sys

import yaml

NOM = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def lire(skill_md):
    texte = skill_md.read_text(encoding="utf-8")
    if not texte.startswith("---\n"):
        raise ValueError("SKILL.md doit commencer par un en-tête YAML entre deux lignes ---")
    fin = texte.index("\n---", 4)
    entete = yaml.safe_load(texte[4:fin]) or {}
    corps = texte[fin + 4:]
    return entete, corps


def valider(dossier):
    erreurs = []
    skill_md = dossier / "SKILL.md"
    if not skill_md.exists():
        return [f"{dossier.name} : SKILL.md manquant"]
    try:
        entete, corps = lire(skill_md)
    except Exception as exc:  # en-tête illisible
        return [f"{dossier.name} : {exc}"]
    nom = entete.get("name")
    if not isinstance(nom, str) or not 1 <= len(nom) <= 64 or not NOM.match(nom):
        erreurs.append(f"{dossier.name} : name invalide « {nom} »")
    elif nom != dossier.name:
        erreurs.append(f"{dossier.name} : name « {nom} » différent du nom du dossier")
    description = entete.get("description")
    if not isinstance(description, str) or not 1 <= len(description.strip()) <= 1024:
        erreurs.append(f"{dossier.name} : description absente ou de plus de 1024 caractères")
    compat = entete.get("compatibility")
    if compat is not None and (not isinstance(compat, str) or not 1 <= len(compat) <= 500):
        erreurs.append(f"{dossier.name} : compatibility de 1 à 500 caractères")
    meta = entete.get("metadata")
    if meta is not None and (not isinstance(meta, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in meta.items())):
        erreurs.append(f"{dossier.name} : metadata doit associer des chaînes à des chaînes")
    if len(corps.splitlines()) >= 500:
        erreurs.append(f"{dossier.name} : corps de SKILL.md trop long (500 lignes au plus)")
    return erreurs


def main():
    racine = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "skills")
    dossiers = sorted(p for p in racine.iterdir() if p.is_dir())
    erreurs = [e for d in dossiers for e in valider(d)]
    for e in erreurs:
        print(f"ERREUR  {e}")
    print(f"{len(dossiers)} skill(s) vérifié(s), {len(erreurs)} erreur(s).")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
