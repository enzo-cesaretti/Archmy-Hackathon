# Archmy

Archmy est un projet de numérisation des archives médicales hospitalières, des documents du XIXe siècle à aujourd'hui, dont une grande partie est manuscrite. L'objectif est de rendre ces archives consultables et exploitables grâce à la reconnaissance de texte (OCR et reconnaissance d'écriture manuscrite), tout en respectant les exigences de confidentialité des données de santé.

## Origine du projet

- **Idée et besoin** : le projet a été pensé par l'**hôpital de Moulins**.
- **Études et preuve de concept (POC)** : elles ont été réalisées lors du **hackathon organisé par Epitech en partenariat avec l'hôpital de Moulins**.

## Structure du dépôt

```
.
├── README.md
└── docs/
    ├── adr/          Architecture Decision Records (ADR-001 à ADR-012)
    ├── protocoles/   Protocoles opérationnels (phase 0, numérisation)
    └── etudes/       Études techniques (solutions de stockage)
```

### Documentation

| Dossier | Contenu |
|---------|---------|
| [`docs/adr/`](docs/adr/) | Les décisions d'architecture, de l'architecture cible au banc d'essai. Voir l'[index des ADR](docs/adr/README.md). |
| [`docs/protocoles/`](docs/protocoles/) | [Phase 0 : audit, récolement et préparation des archives](docs/protocoles/phase-0-audit-recolement-preparation.md) ([PDF](docs/protocoles/phase-0-audit-recolement-preparation.pdf)) et [protocole de numérisation](docs/protocoles/protocole-de-numerisation.pdf). |
| [`docs/etudes/`](docs/etudes/) | [Étude des solutions de stockage des données numériques](docs/etudes/etude-solutions-stockage.md) ([PDF](docs/etudes/etude-solutions-stockage.pdf)). |

## Statut

Projet en phase d'étude et de prototypage.
