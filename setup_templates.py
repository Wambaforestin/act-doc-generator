from docx import Document
import os

def creer_template_word_initial():
    # Crée un fichier template Word avec les balises Jinja2 nécessaires.
    # Cela permet d'éviter de devoir télécharger un fichier externe.
    
    chemin_template = os.path.join("templates", "template_cours.docx")
    
    # Création du document
    doc = Document()
    
    # Ajout des variables dynamiques (Syntaxe Jinja2 pour docxtpl)
    doc.add_heading('{{ formation.titre }}', 0)
    doc.add_paragraph('Réf: {{ formation.code }}')
    doc.add_paragraph('{{ description }}')
    
    # Boucle sur les modules
    doc.add_paragraph('Programme :', style='Heading 2')
    
    # Note: docxtpl utilise {%p ... %} pour les paragraphes
    doc.add_paragraph('{%p for mod in modules %}')
    doc.add_paragraph('Module : {{ mod.nom }}', style='List Bullet')
    doc.add_paragraph('Détails : {{ mod.details }}')
    doc.add_paragraph('{%p endfor %}')
    
    # Création du dossier templates s'il n'existe pas
    if not os.path.exists("templates"):
        os.makedirs("templates")
        
    doc.save(chemin_template)
    print(f"Template Word initialisé : {chemin_template}")

if __name__ == "__main__":
    creer_template_word_initial()