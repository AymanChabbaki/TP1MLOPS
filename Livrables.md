# Livrables : Passage d’un prototype à une chaîne exploitable

## 1. Tableau d’analyse des problèmes

| Catégorie | Limites identifiées dans le prototype actuel | Conséquences et Risques pour la production |
| :--- | :--- | :--- |
| **Données** | - Données au format CSV non versionnées.<br>- Nettoyage effectué de façon manuelle. | - Perte de reproductibilité (impossible de retrouver les données exactes d'un entraînement passé).<br>- Fort risque d'erreur humaine et perte de temps lors des mises à jour hebdomadaires. |
| **Modèle** | - Modèle sauvegardé localement (sur l'ordinateur du développeur).<br>- Métriques figées dans un simple slide de présentation.<br>- Absence de surveillance (monitoring) post-déploiement. | - "Bus factor" élevé : si l'ordinateur crash ou si la personne part, le modèle est perdu.<br>- Impossibilité d'évaluer la dérive du modèle (Data/Concept Drift) au fil du temps. |
| **Opérations & Gouvernance** | - Architecture monolithique dans un Notebook Python unique.<br>- Aucune étape automatisée.<br>- Absence totale de documentation.<br>- Le métier exige un score fiable chaque semaine. | - Code très difficile à maintenir, tester et mettre en production (CI/CD impossible en l'état).<br>- Le score hebdomadaire n'est pas garanti car il dépend d'une exécution manuelle faillible. |

---

## 2. Schéma simple du cycle de vie cible (Démarche DataOps/MLOps)

```mermaid
graph TD
    subgraph Phase 1 : DataOps
        A[(Sources brutes)] --> B[Pipeline Ingestion & Nettoyage]
        B --> C[Data Versioning - ex: DVC]
    end

    subgraph Phase 2 : MLOps - Entraînement
        C --> D[Entraînement Automatisé - via CI/CD]
        D --> E[Tracking & Model Registry - ex: MLflow]
    end

    subgraph Phase 3 : Déploiement & Inférence
        E --> F[Inférence Batch Hebdomadaire]
        F --> G[Envoi des Scores au Métier]
    end

    subgraph Phase 4 : Monitoring
        G --> H[Surveillance Data/Concept Drift]
        H -.Déclenche nouvel entraînement si baisse alerte.-> B
    end
```

---

## 3. Séparation claire des responsabilités DataOps / MLOps

### 📦 Périmètre DataOps
Le DataOps se concentre sur l'assurance qualité, le flux de données et la reproductibilité de l'information.
*   **Création du pipeline de données :** Automatisation de l'ingestion, du traitement et du nettoyage (excluant toute modification manuelle de CSV).
*   **Tests de qualité de données :** Validation automatique de la structure et de la cohérence des données entrantes.
*   **Versionnement (Data Versioning) :** Traçabilité des jeux de données d'entraînement et de test à travers le temps.

### 🤖 Périmètre MLOps
Le MLOps se concentre sur l'intégration continue du code ML, la traçabilité des entraînements et la fiabilité du modèle en production.
*   **Architecture & CI/CD :** Refactoring du Notebook en scripts modulaires et gestion du code via Git avec tests automatisés.
*   **Expérimentation & Model Registry :** Suivi des hyperparamètres, des métriques et archivage standardisé des artefacts de modèles (MLflow).
*   **Déploiement & Automatisation :** Orchestration de l'exécution du code d'inférence (score hebdomadaire).
*   **Monitoring :** Surveillance des performances techniques et de l'exactitude des prédictions (détections de dérives temporelles).

---

## 4. Mini feuille de route de transformation (Actions prioritaires)

1.  **Mois 1 - Refactoring & Git :** Restructurer le notebook Jupyter en scripts Python de production (`data_clean.py`, `train.py`, `predict.py`) et versionner le code via Git.
2.  **Mois 1 - Isolation de l'environnement :** Geler les dépendances (création d'un `requirements.txt` ou d'une image Docker).
3.  **Mois 2 - Versioning & Tracking :** Implémenter MLflow pour la traçabilité du modèle et DVC (Data Version Control) pour lier le modèle à un snapshot exact des données.
4.  **Mois 2 - Pipeline DataOps :** Développer et tester le script de nettoyage automatique des données pour qu'il soit exécutable sans intervention humaine.
5.  **Mois 3 - Inférence Batch & Orchestration :** Finaliser le script d'inférence hebdomadaire et le planifier via un ordonnanceur (CRON bash, Apache Airflow ou GitHub Actions).
6.  **Mois 4 - Monitoring basique et Documentation :** Ajouter de la journalisation (logs), créer des alertes simples en cas d'échec du scoring, et rédiger le *runbook* d'exploitation.

---

## 5. Conclusion : “Pourquoi ce prototype n’est pas encore industrialisable ?”

Le prototype actuel, bien qu’il apporte une preuve de concept (POC) convaincante sur la faisabilité mathématique de prédire le désabonnement client, relève plus de l'artisanat que de l'ingénierie logicielle robuste. Il n'est pas industrialisable et ne peut être mis en production en l'état pour plusieurs raisons critiques liées à la **fiabilité**, l'**automatisation** et la **traçabilité**.

Tout d'abord, l'architecture repose exclusivement sur un Notebook Jupyter ainsi que sur du nettoyage purement manuel de la donnée. Ce procédé empirique ne garantit aucune résilience. Étant donné que le métier exige un score hebdomadaire fiable, le fait qu'un ingénieur doive nettoyer un CSV à la main puis exécuter des cellules de code "dans le bon ordre" expose l'entreprise à un immense risque d'erreur humaine. Un simple oubli (colonne manquante, mauvaise manipulation du fichier brut) casserait le système. Sans automatisation (DataOps/CI/CD) ni orchestration, la régularité et la qualité du score rendu à l'équipe métier ne peuvent être promises ("SLA" impossible à tenir).

Ensuite, nous constatons une rupture de la traçabilité ("Code + Data = Modèle"). Le Machine Learning n'est pas uniquement du code : si l'historique exact des données ou les métriques du modèle enregistré localement sont perdus, ce modèle se transforme en une "boîte noire" impossible à auditer ou à reproduire. En cas de départ de la personne ayant codé ce Notebook ("Bus factor élevé"), son ordinateur pourrait contenir l'unique version fonctionnelle du logiciel, sans aucune documentation permettant un transfert de connaissances. Le système est donc hautement vulnérable intellectuellement et techniquement.

Enfin, c'est l'absence systémique de mécanismes de sécurité opérationnelle qui disqualifie ce prototype. En ignorant la mise en place d'un monitoring actif, nous courons le danger "silencieux" d'un modèle qui dérive. Les données des clients fluctuent avec le temps, abaissant silencieusement la précision des algorithmes (Concept et Data Drift). Sans boucle de retour ni alertes, ce processus statique continuera de fournir inlassablement des prédictions qui deviendront chaque jour un peu plus erronées, induisant les stratégies de rétention client en erreur de façon invisible. Industrialiser ce système, c'est justement lui conférer ces filets de protection.
