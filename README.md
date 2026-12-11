<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/charte-graphique/archmy-logo-sombre.svg">
    <img src="docs/charte-graphique/archmy-logo.svg" alt="Archmy" width="380">
  </picture>
</h1>

Archmy est un projet de numérisation des archives médicales hospitalières, des documents du XIXe siècle à aujourd'hui, dont une grande partie est manuscrite. L'objectif est de rendre ces archives consultables et exploitables grâce à la reconnaissance de texte (OCR et reconnaissance d'écriture manuscrite), tout en respectant les exigences de confidentialité des données de santé.

## Origine du projet

- **Idée et besoin** : le projet a été pensé par l'**hôpital de Moulins**.
- **Études et preuve de concept (POC)** : elles ont été réalisées lors du **hackathon organisé par Epitech en partenariat avec l'hôpital de Moulins**.

## Structure du dépôt

```
.
├── README.md
└── docs/
    ├── adr/          Architecture Decision Records (ADR-001 à ADR-014)
    ├── diagrammes/   Diagrammes (protocole de numérisation)
    └── presentation/ Vidéo de présentation de l'application et ses sources
```

### Documentation

| Dossier | Contenu |
|---------|---------|
| [`docs/adr/`](docs/adr/) | Les décisions d'architecture, de l'architecture cible au banc d'essai. Voir l'[index des ADR](docs/adr/README.md). |
| [`docs/charte-graphique/`](docs/charte-graphique/) | Charte graphique (voir le [guide](docs/charte-graphique/README.md)). Logo : [version claire](docs/charte-graphique/archmy-logo.svg), [version sombre](docs/charte-graphique/archmy-logo-sombre.svg), [icône seule](docs/charte-graphique/archmy-icone.svg). |
| [`docs/diagrammes/`](docs/diagrammes/) | [Diagramme du protocole de numérisation](docs/diagrammes/protocole-de-numerisation.pdf). |
| [`docs/presentation/`](docs/presentation/) | La vidéo de présentation de l'application (aperçu sans narrateur) et sa chaîne de rendu. |

## Statut

Projet en phase d'étude et de prototypage.
