# Churn Prediction - MLOps Pipeline

Ce projet est la version industrialisée du prototype de prédiction de désabonnement client. Il implémente les bonnes pratiques DataOps et MLOps définies dans l'étude de cas.

## Architecture du Projet

```text
TP1MLOPS/
├── data/               # Données brutes et nettoyées (géré par DVC)
├── notebooks/          # Notebooks exploratoires (historique)
├── models/             # Modèles sauvegardés
├── src/                # Scripts Python de production
│   ├── data_clean.py   # Script de nettoyage des données
│   ├── train.py        # Script d'entraînement avec MLflow
│   └── predict.py      # Script d'inférence batch hebdomadaire
├── requirements.txt    # Dépendances du projet
└── README.md           # Documentation actuelle
```

## Prérequis

1. Créer un environnement virtuel Python :
   ```bash
   python -m venv venv
   source venv/bin/activate  # Sur Windows: venv\Scripts\activate
   ```
2. Installer les dépendances :
   ```bash
   pip install -r requirements.txt
   ```

## Utilisation

1. **Nettoyage des données** (DataOps) :
   ```bash
   python src/data_clean.py
   ```
2. **Entraînement du Modèle** (MLOps) :
   ```bash
   python src/train.py
   ```
   *Note: Les métriques et le modèle seront enregistrés automatiquement dans MLflow.*
3. **Inférence (Score hebdomadaire)** :
   ```bash
   python src/predict.py
   ```

## Tracking MLflow
Pour visualizar les expérimentations :
```bash
mlflow ui
```
Ouvrez votre navigateur sur `http://localhost:5000`.