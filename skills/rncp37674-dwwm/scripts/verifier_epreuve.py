#!/usr/bin/env python3
"""Vérifie une proposition d'épreuve (YAML) avant de la remettre au formateur.

Usage : python scripts/verifier_epreuve.py epreuve.yaml
Code de sortie : 0 si l'épreuve est conforme, 1 sinon. Les avertissements
n'empêchent pas la remise, mais doivent être signalés au formateur.
Dépendance : PyYAML.
"""
import pathlib
import sys

import yaml

RACINE = pathlib.Path(__file__).resolve().parent.parent
REFERENTIEL = RACINE / "assets" / "referentiel-piolet.yaml"

CHAMPS = ["id", "titre", "offre", "duree_minutes", "consignes", "livrables", "criteres", "provenance"]
VERBES_VAGUES = ["maîtrise", "maitrise", "connaît", "connait", "comprend", "sait ", "est capable"]
SUR_LA_PERSONNE = ["émotion", "emotion", "personnalité", "personnalite", "origine", "religion",
                   "santé", "visage", "voix", "âge"]
PROVENANCES = {"proposition-ia", "formateur", "expert-metier"}


def competences():
    ref = yaml.safe_load(REFERENTIEL.read_text(encoding="utf-8"))
    return {c["id"] for bloc in ref["blocs"] for c in bloc["competences"]}


def verifier(chemin):
    epreuve = yaml.safe_load(pathlib.Path(chemin).read_text(encoding="utf-8")) or {}
    erreurs, avertissements = [], []

    for champ in CHAMPS:
        if champ not in epreuve:
            erreurs.append(f"champ manquant : {champ}")

    duree = epreuve.get("duree_minutes")
    if not isinstance(duree, int) or not 30 <= duree <= 240:
        erreurs.append("duree_minutes : un entier entre 30 et 240")

    connues = competences()
    criteres = epreuve.get("criteres") or []
    if not 3 <= len(criteres) <= 6:
        erreurs.append(f"{len(criteres)} critère(s) : il en faut de 3 à 6")
    for i, critere in enumerate(criteres, 1):
        texte = str(critere.get("texte", "")).strip()
        bas = texte.lower()
        code = critere.get("competence")
        if not texte:
            erreurs.append(f"critère {i} : texte vide")
        if code != "transverse" and code not in connues:
            erreurs.append(f"critère {i} : compétence inconnue « {code} »")
        if not critere.get("verification"):
            erreurs.append(f"critère {i} : dire comment on le vérifie")
        if any(mot in bas for mot in SUR_LA_PERSONNE):
            erreurs.append(f"critère {i} : porte sur la personne, pas sur le travail")
        if any(verbe in bas for verbe in VERBES_VAGUES):
            avertissements.append(f"critère {i} : verbe non observable, à reformuler")

    provenance = epreuve.get("provenance")
    if provenance not in PROVENANCES:
        erreurs.append("provenance : proposition-ia, formateur ou expert-metier")
    if provenance == "proposition-ia" and epreuve.get("statut") == "valide-pour-entrainement":
        erreurs.append("une proposition d'IA ne sert jamais d'exemple d'entraînement (garde de provenance)")

    return erreurs, avertissements


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    erreurs, avertissements = verifier(sys.argv[1])
    for message in erreurs:
        print(f"ERREUR  {message}")
    for message in avertissements:
        print(f"ATTENTION  {message}")
    if not erreurs:
        print("Épreuve conforme." + (" Avertissements à signaler au formateur." if avertissements else ""))
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
