#!/usr/bin/env python3
"""
Create a sample CV PDF for testing the CV extractor.
"""

import fitz  # PyMuPDF

def create_cv_pdf(output_path: str = "sample_cv.pdf"):
    """Create a sample CV PDF."""

    cv_text = """VITAE

Informations Personnelles:

· Nom: HARAKAT
· Prénom : Youness
· Adresse : Casablanca, Maroc
· Téléphone : +212 773-623938
· Email: harakaty56@gmail.com
· Statut matrimonial : Célibataire

Profil Professionnel:
Jeune diplômé en Économie et Gestion, motivé et rigoureux. Expérience en milieu industriel dans la gestion de stock et l'opération de machines de production. À la recherche d'un poste challengeant pour mettre à profit mes compétences.

Formation:

· 2023 Licence en Économie et Gestion - Université Hassan II, Casablanca
· 2022 DEUG en Économie et Gestion - Université Hassan II, Casablanca
· 2019 Baccalauréat en Économie et Gestion - Lycée Technique Imam Malik, Berrechid

Expérience Professionnelle:

· 2023-2024 Gestionnaire de Stock - LEONI
  · Gestion des entrées et sorties de fils électriques
  · Participation aux inventaires physiques
  · Suivi des niveaux de stock et commandes
· 2023 Opérateur de Production - LEONI (6 mois)
  · Opération de machines à câbler
  · Respect des normes de qualité et de sécurité
  · Atteinte des objectifs de production quotidiens
· 2022-2023 Opérateur de Production - La Maison du Cérame (6 mois)
  · Gestion de machines de production céramique
  · Contrôle qualité des produits finis
  · Maintenance préventive des équipements
· 2022 Assistant Commercial - LEONI (Stage - 2 mois)
  · Soutien à l'équipe commerciale
  · Préparation de documents administratifs
  · Relation clientèle

Compétences:

· Informatique: Maîtrise de Microsoft Word, Excel
· Langues: Arabe (langue maternelle), Français (courant), Anglais (intermédiaire)
· Techniques: Gestion de stock, Opération de machines de production

Centres d'Intérêt:
Actualité économique, technologies industrielles, lecture
"""

    # Create a new PDF
    doc = fitz.open()  # New empty PDF
    page = doc.new_page(width=595, height=842)  # A4 size

    # Define starting position
    x = 50
    y = 50
    line_height = 15
    font_size = 11

    # Split text into lines and insert each line
    lines = cv_text.split('\n')

    for line in lines:
        if y > 800:  # Near bottom of page, create new page
            page = doc.new_page(width=595, height=842)
            y = 50

        # Insert text line by line
        page.insert_text(
            (x, y),
            line,
            fontsize=font_size,
            fontname="helv"
        )
        y += line_height

    # Save the PDF
    doc.save(output_path)
    doc.close()

    print(f"Sample CV PDF created: {output_path}")
    return output_path


if __name__ == "__main__":
    create_cv_pdf()
