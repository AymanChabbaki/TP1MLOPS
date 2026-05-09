import pandas as pd
import joblib
import os

def predict_weekly_batch(data_path: str, model_path: str, output_path: str):
    if not os.path.exists(model_path):
        print(f"Erreur : Aucun modèle trouvé à {model_path}. Entraînez le modèle d'abord.")
        return

    print("Chargement du modèle de production...")
    model = joblib.load(model_path)
    
    print(f"Chargement des nouvelles données depuis {data_path}...")
    # Simulation de nouvelles données hebdomadaires
    if not os.path.exists(data_path):
        os.makedirs(os.path.dirname(data_path), exist_ok=True)
        df_new = pd.DataFrame({
            'client_id': range(200, 210),
            'age': [28, 45, 32, 60, 22, 50, 39, 41, 29, 36],
            'duree_abonnement_mois': [2, 36, 12, 60, 1, 48, 24, 18, 5, 8]
        })
        df_new.to_csv(data_path, index=False)
        
    df = pd.read_csv(data_path)
    X_new = df[['age', 'duree_abonnement_mois']]
    
    print("Calcul des scores de désabonnement (Batch Inference)...")
    predictions = model.predict(X_new)
    probabilities = model.predict_proba(X_new)[:, 1]
    
    df['churn_prediction'] = predictions
    df['churn_probability'] = probabilities
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    
    print(f"Scores calculés et exportés avec succès vers {output_path} ! L'équipe métier peut les récupérer.")
    print("Aperçu des prédictions :")
    print(df[['client_id', 'churn_prediction', 'churn_probability']].head())

if __name__ == "__main__":
    predict_weekly_batch("data/raw/weekly_clients.csv", "models/churn_model.pkl", "data/processed/weekly_scores.csv")
