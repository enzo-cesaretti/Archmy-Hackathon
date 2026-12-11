# ÉTUDE DES SOLUTIONS DE STOCKAGE DES DONNÉES NUMÉRIQUES
### Projet de numérisation des archives du Centre Hospitalier de Moulins-Yzeure (CHMY)

**Périmètre :** Étude des solutions de stockage Cloud  
**Orientation privilégiée :** Microsoft Azure  
**Date :** Décembre 2026

## 1. Analyse des besoins de stockage du CHMY

Le CHMY dispose d'environ 10 kilomètres d'archives papier répartis dans huit salles de stockage à Moulins et Yzeure.

Le projet consiste à numériser ces archives et à les rendre facilement accessibles aux professionnels de santé autorisés, notamment grâce à l'intelligence artificielle.

L'infrastructure devra permettre de :
- Stocker plusieurs millions de documents numériques.
- Garantir la sécurité et la confidentialité des données médicales.
- Assurer une disponibilité adaptée aux besoins hospitaliers.
- Faciliter la recherche et la consultation des documents.
- Garantir la conservation des archives dans le temps.
- Permettre une augmentation progressive des capacités.

## 2. Estimation du volume des archives numériques

Le volume nécessaire dépendra du nombre de pages, de leur résolution et du format de numérisation.

À titre indicatif, trois scénarios peuvent être envisagés :

| Scénario | Nombre de pages | Volume estimé |
|---|---:|---:|
| Minimal | 10 millions | 2,5 To |
| Intermédiaire | 20 millions | 10 To |
| Élevé | 40 millions | 40 To |

Ces estimations devront être confirmées par un échantillonnage des archives physiques.

Il faudra également prévoir de l'espace supplémentaire pour les données OCR, les métadonnées, les index de recherche et les sauvegardes.

## 3. Présentation des architectures Cloud

Trois architectures peuvent être étudiées :

**Cloud public :** les données sont hébergées chez un fournisseur spécialisé comme Microsoft Azure, AWS ou OVHcloud.

**Cloud privé :** l'infrastructure est dédiée à l'établissement, avec une maîtrise plus importante des équipements et de leur exploitation.

**Cloud hybride :** une partie des traitements et du stockage est réalisée localement, tandis que les archives sont hébergées dans le Cloud.

Pour le CHMY, les architectures Cloud public et hybride méritent une attention particulière.

## 4. Étude approfondie de Microsoft Azure

Compte tenu de la collaboration existante entre le CHMY et Microsoft et de l'utilisation de Copilot en interne, Microsoft Azure constitue une solution privilégiée à étudier.

Ses principaux avantages sont :
- Une intégration possible avec l'environnement Microsoft existant.
- Une capacité de stockage évolutive.
- Des services de sauvegarde et de sécurité.
- Des outils d'intelligence artificielle.
- Une gestion centralisée des utilisateurs et des accès.

Azure pourrait ainsi accueillir les archives numériques et faciliter leur exploitation par les futures applications du CHMY.

## 5. Étude d'Azure Blob Storage

Azure Blob Storage est le service de stockage objet de Microsoft. Il permet de conserver de grandes quantités de fichiers, notamment des PDF, des images et des documents numérisés.

Il propose quatre niveaux de stockage :

| Niveau | Utilisation |
|---|---|
| Hot | Documents fréquemment consultés |
| Cool | Documents consultés occasionnellement |
| Cold | Documents rarement consultés |
| Archive | Documents nécessitant une conservation avec un accès différé |

Cette organisation permet d'adapter les coûts à la fréquence de consultation des archives.

Azure Blob Storage représente donc une solution intéressante pour le stockage des documents numérisés du CHMY.

## 6. Analyse des mécanismes de sauvegarde et de réplication

La protection des archives nécessite plusieurs mécanismes complémentaires.

Microsoft Azure propose différentes options de redondance :

- LRS : réplication dans un même centre de données.
- ZRS : réplication entre plusieurs zones de disponibilité.
- GRS : réplication vers une région géographique secondaire.
- GZRS : combinaison de réplication entre zones et vers une région secondaire.

Il est également recommandé de prévoir des sauvegardes indépendantes, une protection contre les suppressions accidentelles et des tests réguliers de restauration.

## 7. Étude des coûts de stockage

Le coût du stockage Cloud dépend de plusieurs facteurs :

- Le volume total des documents.
- Le niveau de stockage choisi.
- Le type de redondance.
- Les opérations de lecture et d'écriture.
- Les frais de récupération et de transfert.
- Les services complémentaires utilisés.

Une simulation devra être réalisée avec le calculateur officiel de Microsoft Azure afin de comparer plusieurs scénarios de capacité.

Outil : https://azure.microsoft.com/fr-fr/pricing/calculator/

## 8. Sécurité et certification HDS

Les archives hospitalières contiennent des données de santé personnelles nécessitant une protection renforcée.

Le choix de l'hébergeur devra donc prendre en compte :

- La certification HDS applicable aux services utilisés.
- Le respect du RGPD.
- Le chiffrement des données.
- La gestion des habilitations.
- La traçabilité des consultations.
- La localisation des données.
- Les sauvegardes et la continuité d'activité.

Microsoft dispose d'une offre Azure couverte par la certification HDS pour les services et régions entrant dans son périmètre.

La conformité devra être vérifiée pour chaque service envisagé avec la DSI et le DPO du CHMY.

## 9. Comparaison Azure, AWS et OVHcloud

| Critères | Microsoft Azure | AWS | OVHcloud |
|---|---|---|---|
| Stockage objet | Blob Storage | Amazon S3 | Object Storage |
| Stockage froid | Oui | Oui | Selon offre |
| Services IA | Azure AI | AWS AI | Selon offre |
| Gestion des identités | Entra ID | IAM | IAM |
| Certification HDS | Oui, selon périmètre | Oui, selon périmètre | À vérifier |
| Intégration Microsoft | Native | À développer | À développer |

Microsoft Azure présente une cohérence particulière avec l'environnement informatique actuel du CHMY.

AWS et OVHcloud restent néanmoins des alternatives à comparer sur les plans financier, technique et réglementaire.

## 10. Proposition d'une architecture cible

L'architecture proposée repose principalement sur Microsoft Azure.

Le fonctionnement serait organisé comme suit :

1. Numérisation des documents sur les sites de Moulins et Yzeure.
2. Transfert sécurisé des fichiers vers Azure.
3. Conservation des documents originaux dans Azure Blob Storage.
4. Extraction automatique des informations avec Azure AI Document Intelligence.
5. Indexation des documents avec Azure AI Search.
6. Gestion des métadonnées dans une base de données.
7. Consultation via un portail sécurisé destiné aux professionnels de santé.
8. Sauvegarde et réplication des données selon les exigences de disponibilité.

Une architecture hybride pourra également être étudiée pour conserver une capacité de traitement locale.

## CONCLUSION

Microsoft Azure constitue une solution pertinente à étudier pour accompagner la transformation numérique des archives du CHMY.

La collaboration existante avec Microsoft et l'utilisation de Copilot représentent des éléments favorables à l'intégration de cet environnement.

Azure Blob Storage pourrait assurer la conservation des documents numérisés, tandis que les autres services Azure permettraient leur indexation, leur sécurisation et leur exploitation par l'intelligence artificielle.

Avant toute décision définitive, il sera nécessaire de confirmer le volume réel des archives, d'établir une estimation financière et de vérifier les exigences de certification HDS.

L'objectif est de mettre en place une infrastructure évolutive, sécurisée et durable, facilitant l'accès aux archives pour les professionnels de santé autorisés.