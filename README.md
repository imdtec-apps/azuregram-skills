# Skills IMDTEC : un titre RNCP, un skill

Ce dépôt réunit les **skills** utilisés par Azuregram et Skillvora, au format ouvert
[Agent Skills](https://agentskills.io/specification). Un skill est un dossier
d'instructions et de références, chargé seulement quand une tâche le demande.

Premier skill : **`rncp37674-dwwm`**, pour le titre professionnel Développeur web et web
mobile (RNCP37674). Il aide le modèle à proposer une épreuve et une grille à partir d'une
offre d'emploi ; le formateur décide.

```
skills/rncp37674-dwwm/
├── SKILL.md                     instructions, chargées à l'activation
├── references/
│   ├── referentiel.md           blocs BC01 et BC02, compétences C1 à C8
│   ├── epreuves.md              modèle d'épreuve
│   └── grilles.md               règles des critères observables
├── assets/
│   ├── referentiel-piolet.yaml  le même référentiel, lu par Piolet
│   └── exemple-epreuve.yaml     un exemple fictif complet
└── scripts/
    └── verifier_epreuve.py      vérifie une proposition avant remise
```

## Comment le skill et Piolet travaillent ensemble

Un skill **n'entraîne pas** le modèle. Il lui donne des instructions au moment de répondre.
L'entraînement, lui, passe par Piolet, sur des exemples écrits par des formateurs.
Les deux partagent **un seul référentiel** : `assets/referentiel-piolet.yaml`.

1. **Les formateurs écrivent** les tâches d'entraînement et les examens
   (`provenance: formateur`), dans le dossier Piolet du titre.
2. **Piolet entraîne et certifie** le modèle, compétence par compétence, sur ce
   référentiel ([dépôt Piolet](https://github.com/imdtec-apps/piolet)).
3. **Azuregram utilise le skill** : SkillMatch reconnaît le titre, la passerelle charge
   le skill, le modèle propose une épreuve, le formateur valide.

Règle de provenance : une épreuve proposée par un modèle d'IA reste une proposition. Elle
n'entre jamais dans les données d'entraînement ; `verifier_epreuve.py` le refuse.

## Dans Azuregram

`outils/charger_skills.py` montre le chargement progressif en trois niveaux :
le catalogue (nom et description) à chaque requête, les instructions à l'activation,
les références seulement si besoin. Chaque activation est journalisée par la passerelle.

## Vérifier

```bash
pip install pyyaml
python outils/valider_skills.py skills
python skills/rncp37674-dwwm/scripts/verifier_epreuve.py skills/rncp37674-dwwm/assets/exemple-epreuve.yaml
```

Ces vérifications tournent aussi à chaque envoi, dans GitHub Actions.

## Ajouter un titre

Un nouveau dossier `skills/rncpXXXXX-nom/`, avec le même plan. Le champ `name` doit être
égal au nom du dossier : minuscules, chiffres et tirets, 64 caractères au plus.

## Licences

Code et instructions : Apache-2.0 (voir `LICENSE`). Intitulés des compétences : données
publiques de France compétences, sous Licence Ouverte 2.0 (voir `NOTICE`).
