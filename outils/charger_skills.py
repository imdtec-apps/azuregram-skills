#!/usr/bin/env python3
"""Chargement progressif des skills, à intégrer dans la passerelle Azuregram.

Trois niveaux, comme le prévoit la spécification Agent Skills :
1. catalogue()  : le nom et la description de chaque skill, ajoutés à chaque requête ;
2. activer()    : le corps de SKILL.md, chargé quand un skill est choisi ;
3. ressource()  : un fichier du skill (references/, assets/), chargé seulement si besoin.

Le choix du skill peut venir de Piolet SkillMatch : il renvoie un code RNCP, et
skill_pour_rncp() retrouve le skill dont metadata.rncp correspond.
Chaque activation doit être journalisée par la passerelle (fiche « Observabilité »).

Exemple :
    biblio = Bibliotheque("skills")
    systeme = "Skills disponibles :\n" + biblio.catalogue()
    nom = biblio.skill_pour_rncp("RNCP37674")
    instructions = biblio.activer(nom)
    referentiel = biblio.ressource(nom, "references/referentiel.md")
"""
import pathlib

import yaml


class Bibliotheque:
    def __init__(self, racine):
        self.racine = pathlib.Path(racine).resolve()
        self.skills = {}
        for skill_md in sorted(self.racine.glob("*/SKILL.md")):
            texte = skill_md.read_text(encoding="utf-8")
            fin = texte.index("\n---", 4)
            entete = yaml.safe_load(texte[4:fin]) or {}
            self.skills[entete["name"]] = {
                "dossier": skill_md.parent,
                "description": entete["description"],
                "metadata": entete.get("metadata") or {},
                "corps": texte[fin + 4:].strip(),
            }

    def catalogue(self):
        """Niveau 1 : une ligne par skill, pour le message système."""
        return "\n".join(f"- {nom} : {s['description']}" for nom, s in self.skills.items())

    def skill_pour_rncp(self, code):
        """Retrouve le skill d'un titre, à partir du code RNCP renvoyé par SkillMatch."""
        for nom, s in self.skills.items():
            if s["metadata"].get("rncp") == code:
                return nom
        return None

    def activer(self, nom):
        """Niveau 2 : les instructions complètes du skill."""
        return self.skills[nom]["corps"]

    def ressource(self, nom, chemin):
        """Niveau 3 : un fichier du skill, sans jamais sortir de son dossier."""
        dossier = self.skills[nom]["dossier"]
        cible = (dossier / chemin).resolve()
        if dossier not in cible.parents:
            raise ValueError("chemin hors du skill refusé")
        return cible.read_text(encoding="utf-8")


if __name__ == "__main__":
    import sys

    biblio = Bibliotheque(sys.argv[1] if len(sys.argv) > 1 else "skills")
    print(biblio.catalogue())
