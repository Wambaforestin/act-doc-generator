# Générateur de Supports Pédagogiques (Projet ACT)

Description

Ce projet est un outil d'automatisation développé en Python pour Aldemia Campus Touch (ACT).

Il permet de générer automatiquement des supports de formation professionnels (PDF et Word) à partir de données structurées, sans avoir à se soucier de la mise en page manuelle.

Fonctionnalités Clés

- Multi-sources de données : Supporte indifféremment les fichiers YAML (.yaml) et JSON (.json).
- Multi-formats de sortie : Génération de fichiers PDF (via HTML/CSS) et Word (.docx) natifs.
- Architecture Modulaire : Séparation stricte entre la Donnée (Data), la Logique (Python) et la Présentation (Templates).
- Double Interface :
  - Mode Interactif : Menu simple pour une utilisation manuelle.
  - Mode CLI : Interface en ligne de commande pour l'intégration dans des scripts ou pipelines CI/CD.
- Robustesse : Gestion des erreurs de fichiers et validation des données.

Architecture Technique

Le projet respecte les standards de développement logiciel (Clean Code) :

```sh
projet/
├── data/                   # Données sources (Fichiers métiers)
│   ├── cours.yaml
│   └── cours.json
├── output/                 # Dossier de destination des fichiers générés
├── src/                    # Code source logique
│   ├── data_loader.py      # Détection et chargement (JSON/YAML)
│   └── document_factory.py # Moteurs de génération PDF/DOCX
├── templates/              # Modèles de mise en page
│   ├── template.html       # Design pour le PDF
│   └── template_cours.docx # Modèle Word (généré)
├── tests/                  # Tests unitaires (Pytest)
├── main.py                 # Point d'entrée (Hybride CLI/Menu)
└── setup_templates.py      # Utilitaire d'initialisation
```

Installation

Prérequis : Python 3.8 ou supérieur.

Installation des dépendances :

```sh
pip install -r requirements.txt
```

Guide d'Utilisation

1. Initialisation (Première fois)

Lancez ce script pour générer le modèle Word de base nécessaire au fonctionnement :

```sh
python setup_templates.py
```

2. Mode Interactif (Menu)

Idéal pour une utilisation manuelle et guidée. Lancez simplement le script sans arguments :

```sh
python main.py
```

Un menu s'affichera dans le terminal pour vous demander quel format générer (PDF, Word ou les deux).

3. Mode Ligne de Commande (CLI / Automation)

Idéal pour l'intégration continue ou les scripts rapides. Utilisez les arguments (flags) pour piloter le programme.

Générer un PDF directement :

```sh
python main.py --format pdf
```

Générer tous les formats d'un coup :

```sh
python main.py -f all
```

Utiliser un fichier source spécifique (ex: YAML) :

```sh
python main.py --input "data/cours.yaml" --format pdf
```

Options disponibles :

- -f, --format : Format de sortie (pdf, docx, ou all).
- -i, --input : Chemin vers le fichier source (JSON ou YAML).

Tests et Qualité

Pour vérifier le bon fonctionnement des modules (chargement des données, gestion des erreurs), lancez la suite de tests :

```sh
pytest
```

Auteur

Forestin Wamba - Candidat Stage Python  
Projet réalisé dans le cadre de la candidature pour le campus ACT.