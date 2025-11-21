import sys
import os

# Ajoute automatiquement le dossier racine au chemin de Python
# Cela permet aux tests de trouver le dossier 'src' sans erreur
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))