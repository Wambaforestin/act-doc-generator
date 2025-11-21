import os
import sys
import argparse
from src.data_loader import charger_donnees
from src.doc_factory import generer_pdf, generer_docx

# Configuration des chemins par défaut
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_INPUT = os.path.join(BASE_DIR, "data", "cours.json")
OUTPUT_DIR = os.path.join(BASE_DIR, "resultat")
TEMPLATE_HTML = os.path.join(BASE_DIR, "templates", "template.html")
TEMPLATE_DOCX = os.path.join(BASE_DIR, "templates", "template_cours.docx")

def afficher_menu():
    """Affiche le menu interactif."""
    print("GÉNÉRATEUR DE DOCUMENTS ALDEMIA")
    print("1. Générer en PDF")
    print("2. Générer en DOCX (Word)")
    print("3. Générer les deux formats")
    print("4. Quitter")

def traiter_generation(donnees, format_choisi):
    """
    Logique centralisée de génération pour éviter la duplication de code.
    """
    chemin_pdf = os.path.join(OUTPUT_DIR, "support_cours.pdf")
    chemin_docx = os.path.join(OUTPUT_DIR, "support_cours.docx")

    try:
        if format_choisi in ["pdf", "all"]:
            print(f"Génération PDF vers : {chemin_pdf}")
            generer_pdf(donnees, TEMPLATE_HTML, chemin_pdf)
        
        if format_choisi in ["docx", "all"]:
            print(f"Génération Word vers : {chemin_docx}")
            generer_docx(donnees, TEMPLATE_DOCX, chemin_docx)
            
        print("Succès.")
        
    except Exception as e:
        print(f"Erreur lors de la génération : {e}")

def main():
    # 1. Configuration des arguments CLI (Ligne de commande)
    parser = argparse.ArgumentParser(description="Outil d'automatisation de supports pédagogiques (ACT).")
    parser.add_argument("-i", "--input", default=DEFAULT_INPUT, help="Chemin du fichier de données (JSON/YAML).")
    parser.add_argument("-f", "--format", choices=["pdf", "docx", "all"], help="Format de sortie (mode non-interactif).")
    
    args = parser.parse_args()

    # 2. Préparation du dossier de sortie
    if not os.path.exists(OUTPUT_DIR):
        try:
            os.makedirs(OUTPUT_DIR)
        except OSError as e:
            print(f"Erreur critique création dossier : {e}")
            sys.exit(1)

    # 3. Chargement des données
    print(f"Chargement des données depuis : {args.input}")
    try:
        donnees = charger_donnees(args.input)
    except Exception as e:
        print(f"Erreur critique : {e}")
        sys.exit(1)

    # 4. DÉCISION : Mode CLI ou Mode Menu ?
    
    if args.format:
        # --- MODE CLI (Automatique) ---
        print(f" Mode CLI activé : Génération {args.format.upper()}")
        traiter_generation(donnees, args.format)
    
    else:
        # --- MODE INTERACTIF (Menu) ---
        while True:
            afficher_menu()
            choix = input("Votre choix (1-4) : ").strip()

            if choix == "1":
                traiter_generation(donnees, "pdf")
            elif choix == "2":
                traiter_generation(donnees, "docx")
            elif choix == "3":
                traiter_generation(donnees, "all")
            elif choix == "4":
                print("Fermeture du programme.")
                break
            else:
                print("Choix invalide.")

if __name__ == "__main__":
    main()