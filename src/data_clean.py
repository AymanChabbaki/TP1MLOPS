import pandas as pd
import os

def clean_data(input_path: str, output_path: str):
    print(f"Chargement des données depuis {input_path}...")
    
    # Simulation de création de données si elles n'existent pas
    if not os.path.exists(input_path):
        os.makedirs(os.path.dirname(input_path), exist_ok=True)
        # Création de dummy data
        df = pd.DataFrame({
            'client_id': range(1, 101),
            'age': [30, 40, 25, 50, 35] * 20,
            'duree_abonnement_mois': [12, 24, 6, 48, 1] * 20,
            'churn': [0, 0, 1, 0, 1] * 20
        })
        df.to_csv(input_path, index=False)
        
    df = pd.read_csv(input_path)
    
    print("Nettoyage des données...")
    # Suppression des valeurs nulles (exemple de règle de gestion)
    df_cleaned = df.dropna()
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df_cleaned.to_csv(output_path, index=False)
    print(f"Données nettoyées sauvegardées dans {output_path}")

if __name__ == "__main__":
    clean_data("data/raw/clients.csv", "data/processed/clients_cleaned.csv")
