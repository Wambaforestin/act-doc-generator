import pytest
import json
import yaml
import os
from src.data_loader import charger_donnees

def test_chargement_fichier_inexistant():
    """Vérifie que le loader lève bien une erreur si le fichier manque."""
    # On essaie de charger un fichier qui n'existe pas, on s'attend à une FileNotFoundError
    with pytest.raises(FileNotFoundError):
        charger_donnees("fichier_fantome.yaml")

def test_chargement_yaml_valide(tmp_path):
    """Vérifie que le loader lit correctement un fichier YAML valide."""
    # Création d'un fichier YAML temporaire pour le test
    fichier_test = tmp_path / "test.yaml"
    contenu = {"cle": "valeur_yaml"}
    
    with open(fichier_test, 'w', encoding='utf-8') as f:
        yaml.dump(contenu, f)
    
    # Exécution
    resultat = charger_donnees(str(fichier_test))
    
    # Vérification
    assert resultat["cle"] == "valeur_yaml"

def test_chargement_json_valide(tmp_path):
    """Vérifie que le loader lit correctement un fichier JSON valide."""
    # Création d'un fichier JSON temporaire pour le test
    fichier_test = tmp_path / "test.json"
    contenu = {"cle": "valeur_json"}
    
    with open(fichier_test, 'w', encoding='utf-8') as f:
        json.dump(contenu, f)
    
    # Exécution
    resultat = charger_donnees(str(fichier_test))
    
    # Vérification
    assert resultat["cle"] == "valeur_json"

def test_format_inconnu(tmp_path):
    """Vérifie que le loader rejette les extensions inconnues."""
    # Création d'un fichier texte (format non supporté)
    fichier_test = tmp_path / "test.txt"
    fichier_test.write_text("contenu", encoding='utf-8')
    
    # On s'attend à une ValueError avec le message spécifique
    with pytest.raises(ValueError, match="Format non supporté"):
        charger_donnees(str(fichier_test))