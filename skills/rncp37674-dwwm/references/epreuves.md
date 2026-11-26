# Rédiger une épreuve

Une épreuve met le candidat devant une tâche tirée du poste réel, avec un livrable que
l'on peut observer. Elle se rédige en YAML, pour être vérifiée par
`scripts/verifier_epreuve.py`.

## Modèle

```yaml
id: dwwm-2026-001
titre: Titre court, à l'infinitif
offre:
  intitule: Intitulé du poste dans l'offre
  tache_citee: « La tâche telle que l'employeur l'écrit »
duree_minutes: 90                 # entre 30 et 240
blocs: [BC01, BC02]
contexte: >
  Ce que le candidat reçoit : un mini-site, un dépôt, des données de test.
consignes:
  - Ce qu'il doit faire, en phrases courtes.
livrables:
  - Ce qu'il rend : code, tests, court texte d'explication.
criteres:                          # de 3 à 6
  - id: K1
    texte: Un fait observable dans le livrable.
    competence: C7                 # C1 à C8, ou transverse
    verification: test automatique | lecture du code | essai à l'écran | lecture du texte
provenance: proposition-ia         # ou formateur
statut: a-valider                  # a-valider, validee, refusee
```

## Règles

- **Durée réaliste** : 60 à 120 minutes en général.
- **Le livrable prouve la compétence** : on doit pouvoir rejouer ou relire ce que le
  candidat a fait.
- **Les données sont fictives** : jamais de données personnelles réelles dans un énoncé.
- **Une proposition d'IA n'est jamais un exemple d'entraînement.** Le statut
  `valide-pour-entrainement` lui est refusé par le vérificateur.

Exemple complet, fictif : `assets/exemple-epreuve.yaml`.
