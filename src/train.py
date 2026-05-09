import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score
import mlflow
import mlflow.sklearn
import os
import joblib

def train_model(data_path: str, model_output_path: str):
    print("Chargement des données préparées...")
    df = pd.read_csv(data_path)
    
    X = df[['age', 'duree_abonnement_mois']]
    y = df['churn']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Initialisation MLflow
    mlflow.set_experiment("Churn_Prediction")
    
    with mlflow.start_run():
        n_estimators = 100
        max_depth = 5
        
        # Log des hyperparamètres
        mlflow.log_param("n_estimators", n_estimators)
        mlflow.log_param("max_depth", max_depth)
        
        print("Entraînement du modèle RandomForest...")
        model = RandomForestClassifier(n_estimators=n_estimators, max_depth=max_depth, random_state=42)
        model.fit(X_train, y_train)
        
        preds = model.predict(X_test)
        
        # Calcul des métriques
        acc = accuracy_score(y_test, preds)
        prec = precision_score(y_test, preds, zero_division=0)
        rec = recall_score(y_test, preds, zero_division=0)
        
        print(f"Métriques: Accuracy={acc:.2f}, Precision={prec:.2f}, Recall={rec:.2f}")
        
        # Log des métriques et du modèle dans MLflow
        mlflow.log_metric("accuracy", acc)
        mlflow.log_metric("precision", prec)
        mlflow.log_metric("recall", rec)
        mlflow.sklearn.log_model(model, "random_forest_model")
        
        # Sauvegarde locale (fallback)
        os.makedirs(os.path.dirname(model_output_path), exist_ok=True)
        joblib.dump(model, model_output_path)
        print(f"Modèle sauvegardé localement dans {model_output_path}")

if __name__ == "__main__":
    train_model("data/processed/clients_cleaned.csv", "models/churn_model.pkl")
