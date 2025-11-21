import yaml
import json
import os
from typing import Dict, Any

def charger_donnees(chemin_fichier: str) -> Dict[str, Any]:
    """
    Charge un fichier de données (YAML ou JSON) et retourne un dictionnaire.
    Détecte automatiquement le format selon l'extension.
    
    Args:
        chemin_fichier (str): Chemin vers le fichier source.
        
    Returns:
        Dict[str, Any]: Les données chargées.
    """
    
    if not os.path.exists(chemin_fichier):
        raise FileNotFoundError(f"Le fichier source est introuvable : {chemin_fichier}")
    
    # Détection de l'extension
    _, extension = os.path.splitext(chemin_fichier)
    extension = extension.lower()
    
    try:
        with open(chemin_fichier, 'r', encoding='utf-8') as fichier:
            if extension in ['.yaml', '.yml']:
                return yaml.safe_load(fichier)
            elif extension == '.json':
                return json.load(fichier)
            else:
                raise ValueError(f"Format non supporté : {extension}. Utilisez .json ou .yaml")
            
    except (yaml.YAMLError, json.JSONDecodeError) as erreur:
        raise ValueError(f"Erreur de syntaxe dans le fichier {extension} : {erreur}")