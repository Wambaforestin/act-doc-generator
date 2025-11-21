import os
from jinja2 import Environment, FileSystemLoader
from xhtml2pdf import pisa
from docxtpl import DocxTemplate

def generer_pdf(donnees: dict, chemin_template: str, chemin_sortie: str):

    # Génère un fichier PDF à partir d'un template HTML et de données.
    
    # Configuration de l'environnement de templating
    dossier_template = os.path.dirname(chemin_template)
    nom_template = os.path.basename(chemin_template)
    
    env = Environment(loader=FileSystemLoader(dossier_template))
    template = env.get_template(nom_template)
    
    # Injection des données dans le HTML
    html_rendu = template.render(donnees)
    
    # Création du fichier PDF binaire
    with open(chemin_sortie, "wb") as fichier_pdf:
        pisa_status = pisa.CreatePDF(html_rendu, dest=fichier_pdf)
        
    if pisa_status.err:
        raise RuntimeError("Une erreur est survenue lors de la création du PDF.")
    else:
        print(f"Succès : PDF généré -> {chemin_sortie}")

def generer_docx(donnees: dict, chemin_template: str, chemin_sortie: str):

    # Génère un fichier Word à partir d'un template DOCX.
    
    # Vérification de la présence du template Word
    if not os.path.exists(chemin_template):
        raise FileNotFoundError(f"Le template Word est absent : {chemin_template}")
        
    doc = DocxTemplate(chemin_template)
    
    # Rendu du contexte dans le document Word
    doc.render(donnees)
    
    doc.save(chemin_sortie)
    print(f"Succès : DOCX généré -> {chemin_sortie}")