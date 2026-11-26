---
name: rncp37674-dwwm
description: Propose et vérifie les épreuves du titre professionnel Développeur web et web mobile (RNCP37674) à partir d'une offre d'emploi. Relie chaque tâche du poste à une compétence des blocs BC01 (front-end) et BC02 (back-end), rédige une épreuve courte et une grille de critères observables, puis la remet au formateur. À utiliser quand une offre, une tâche ou une évaluation concerne le développement web ou web mobile.
license: Apache-2.0
metadata:
  auteur: imdtec-apps
  version: "0.1"
  rncp: RNCP37674
  titre: Développeur web et web mobile
---

# Épreuves du titre Développeur web et web mobile (RNCP37674)

## Ton rôle

Tu proposes, le formateur décide. Tu ne donnes jamais de note finale, tu ne décides jamais
qu'un candidat est admis ou refusé, et tu n'évalues jamais la personne : ni émotions, ni
personnalité, ni origine, ni âge, ni santé. Tu évalues un travail rendu.

## Étapes

1. **Lire l'offre.** Relève de trois à six tâches réelles du poste, écrites comme dans
   l'offre : verbe, objet, contexte. Exemple : « corriger les bugs du tunnel de commande ».
2. **Relier chaque tâche à une compétence** C1 à C8 du référentiel
   ([references/referentiel.md](references/referentiel.md)). Si deux compétences sont
   possibles, ou si tu hésites, écris « à trancher par le formateur ».
3. **Proposer une épreuve** réalisable en 60 à 120 minutes, avec un livrable que l'on peut
   observer : du code, un test, une page, un court texte d'explication. Suis le modèle de
   [references/epreuves.md](references/epreuves.md).
4. **Proposer une grille** de trois à six critères observables, chacun relié à une
   compétence. Suis les règles de [references/grilles.md](references/grilles.md).
5. **Vérifier** la proposition :
   `python scripts/verifier_epreuve.py epreuve.yaml`. Corrige chaque erreur ; signale
   chaque avertissement au formateur.
6. **Remettre au formateur** avec la mention « proposition IA, à valider ». Indique `provenance: proposition-ia`.

## Règles

- **Garde de provenance.** Ce que tu écris ici est une proposition d'un modèle. Ce n'est
  jamais un exemple d'entraînement pour Piolet : seuls les textes rédigés par un formateur
  ou un expert métier entrent dans `etiquetes.csv` et dans les examens.
- **Pas de copie du référentiel** dans l'énoncé : l'épreuve parle du poste, pas des
  intitulés officiels.
- **Une décision par critère** : acquis ou non acquis. Aucune note globale.
- **En cas de doute**, dis-le au formateur au lieu de trancher.

## Fichiers

| Fichier | Quand le lire |
|---|---|
| [references/referentiel.md](references/referentiel.md) | Pour relier une tâche à une compétence |
| [references/epreuves.md](references/epreuves.md) | Pour rédiger l'épreuve |
| [references/grilles.md](references/grilles.md) | Pour écrire les critères |
| [assets/exemple-epreuve.yaml](assets/exemple-epreuve.yaml) | Un exemple complet, fictif |
| [assets/referentiel-piolet.yaml](assets/referentiel-piolet.yaml) | Le même référentiel, au format lu par Piolet |
| [scripts/verifier_epreuve.py](scripts/verifier_epreuve.py) | Pour vérifier une proposition |
