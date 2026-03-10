import numpy as np
import pandas as pd 

def load_file(): 
    try:
        data = pd.read_csv('dataset.csv', encoding='utf-8')
        print("Chargement des fichiers reussit")
        print(f"Nombre de lignes: {len(data)}")
        print(data.head())

    except FileNotFoundError:
        print("Le fichier n'est pas trouvé")

    except Exception as e: 
        print(f"Une erreur inatendue est survenue {e}")    
        
load_file()        