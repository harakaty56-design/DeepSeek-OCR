#!/usr/bin/env python3
"""
Script pour générer un CV professionnel en format Word (.docx)
Utilise python-docx pour créer le document
"""

import subprocess
import sys

def install_dependencies():
    """Installe les dépendances nécessaires"""
    print("Installation des dépendances...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "python-docx"])
        print("✓ Dépendances installées avec succès")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Erreur lors de l'installation des dépendances: {e}")
        return False

def generate_docx():
    """Génère un CV en format Word"""
    try:
        from docx import Document
        from docx.shared import Pt, RGBColor, Inches
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        
        print("Création du document Word...")
        
        # Créer un nouveau document
        doc = Document()
        
        # Définir les marges
        sections = doc.sections
        for section in sections:
            section.top_margin = Inches(0.5)
            section.bottom_margin = Inches(0.5)
            section.left_margin = Inches(0.75)
            section.right_margin = Inches(0.75)
        
        # En-tête - Nom
        heading = doc.add_heading('YOUNESS HARAKAT', 0)
        heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
        heading_format = heading.runs[0]
        heading_format.font.color.rgb = RGBColor(102, 126, 234)
        heading_format.font.size = Pt(28)
        
        # Sous-titre
        subtitle = doc.add_paragraph('Gestionnaire de Stock | Économie et Gestion')
        subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
        subtitle_format = subtitle.runs[0]
        subtitle_format.font.size = Pt(14)
        subtitle_format.font.color.rgb = RGBColor(118, 75, 162)
        
        # Informations de contact
        contact = doc.add_paragraph()
        contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
        contact_text = contact.add_run('📍 Casablanca, Maroc  |  📞 +212 773-623938  |  ✉️ harakaty56@gmail.com  |  👤 Célibataire')
        contact_text.font.size = Pt(10)
        
        doc.add_paragraph()  # Espace
        
        # Section Profil Professionnel
        add_section_title(doc, 'PROFIL PROFESSIONNEL')
        profile = doc.add_paragraph(
            'Jeune diplômé en Économie et Gestion, motivé et rigoureux, avec une expérience solide en milieu industriel. '
            'Compétences avérées en gestion de stock et opération de machines de production. Capacité démontrée à respecter '
            'les normes de qualité et de sécurité tout en atteignant les objectifs de production. À la recherche d\'un poste '
            'challengeant pour mettre à profit mes compétences analytiques et opérationnelles dans un environnement dynamique.'
        )
        profile.runs[0].font.size = Pt(11)
        
        # Section Expérience Professionnelle
        add_section_title(doc, 'EXPÉRIENCE PROFESSIONNELLE')
        
        # Expérience 1
        add_experience(doc, 
            'Gestionnaire de Stock', 
            'LEONI', 
            '2023 - 2024',
            [
                'Gestion efficace des entrées et sorties de fils électriques',
                'Participation active aux inventaires physiques et réconciliation des écarts',
                'Suivi rigoureux des niveaux de stock et gestion des commandes',
                'Optimisation des processus de stockage et réduction des pertes'
            ]
        )
        
        # Expérience 2
        add_experience(doc, 
            'Opérateur de Production', 
            'LEONI', 
            '2023 (6 mois)',
            [
                'Opération professionnelle de machines à câbler',
                'Respect strict des normes de qualité et de sécurité',
                'Atteinte constante des objectifs de production quotidiens',
                'Maintenance de premier niveau des équipements'
            ]
        )
        
        # Expérience 3
        add_experience(doc, 
            'Opérateur de Production', 
            'La Maison du Cérame', 
            '2022 - 2023 (6 mois)',
            [
                'Gestion autonome de machines de production céramique',
                'Contrôle qualité rigoureux des produits finis',
                'Maintenance préventive des équipements de production',
                'Contribution à l\'amélioration continue des processus'
            ]
        )
        
        # Expérience 4
        add_experience(doc, 
            'Assistant Commercial', 
            'LEONI', 
            '2022 (Stage - 2 mois)',
            [
                'Soutien efficace à l\'équipe commerciale',
                'Préparation et gestion de documents administratifs',
                'Gestion de la relation clientèle et suivi des demandes'
            ]
        )
        
        # Section Formation
        add_section_title(doc, 'FORMATION')
        
        add_education(doc, 'Licence en Économie et Gestion', 'Université Hassan II, Casablanca', '2023')
        add_education(doc, 'DEUG en Économie et Gestion', 'Université Hassan II, Casablanca', '2022')
        add_education(doc, 'Baccalauréat en Économie et Gestion', 'Lycée Technique Imam Malik, Berrechid', '2019')
        
        # Section Compétences
        add_section_title(doc, 'COMPÉTENCES')
        
        skills = doc.add_paragraph()
        skills.add_run('💻 Informatique: ').bold = True
        skills.add_run('Maîtrise de Microsoft Word, Excel (tableaux croisés dynamiques, formules avancées)\n')
        skills.add_run('🌍 Langues: ').bold = True
        skills.add_run('Arabe (langue maternelle), Français (courant), Anglais (intermédiaire)\n')
        skills.add_run('⚙️ Compétences Techniques: ').bold = True
        skills.add_run('Gestion de stock et inventaire, Opération de machines de production, Contrôle qualité')
        for run in skills.runs:
            run.font.size = Pt(11)
        
        # Section Centres d'Intérêt
        add_section_title(doc, 'CENTRES D\'INTÉRÊT')
        interests = doc.add_paragraph('Actualité économique • Technologies industrielles • Lecture • Veille technologique')
        interests.runs[0].font.size = Pt(11)
        
        # Sauvegarder le document
        output_file = '/vercel/sandbox/cv_youness_harakat.docx'
        doc.save(output_file)
        print(f"✓ Document Word généré avec succès: {output_file}")
        return True
        
    except Exception as e:
        print(f"✗ Erreur lors de la génération du document Word: {e}")
        import traceback
        traceback.print_exc()
        return False

def add_section_title(doc, title):
    """Ajoute un titre de section"""
    from docx.shared import Pt, RGBColor
    heading = doc.add_heading(title, level=1)
    heading_format = heading.runs[0]
    heading_format.font.color.rgb = RGBColor(102, 126, 234)
    heading_format.font.size = Pt(16)

def add_experience(doc, title, company, date, tasks):
    """Ajoute une expérience professionnelle"""
    from docx.shared import Pt, RGBColor
    # Titre et date
    p = doc.add_paragraph()
    title_run = p.add_run(title)
    title_run.bold = True
    title_run.font.size = Pt(12)
    title_run.font.color.rgb = RGBColor(51, 51, 51)
    
    date_run = p.add_run(f'  |  {date}')
    date_run.font.size = Pt(11)
    date_run.font.color.rgb = RGBColor(102, 126, 234)
    
    # Entreprise
    company_p = doc.add_paragraph(company)
    company_run = company_p.runs[0]
    company_run.font.size = Pt(11)
    company_run.font.color.rgb = RGBColor(118, 75, 162)
    company_run.italic = True
    
    # Tâches
    for task in tasks:
        task_p = doc.add_paragraph(task, style='List Bullet')
        task_p.runs[0].font.size = Pt(10)
    
    doc.add_paragraph()  # Espace

def add_education(doc, degree, institution, year):
    """Ajoute une formation"""
    from docx.shared import Pt, RGBColor
    p = doc.add_paragraph()
    degree_run = p.add_run(degree)
    degree_run.bold = True
    degree_run.font.size = Pt(12)
    
    year_run = p.add_run(f'  |  {year}')
    year_run.font.size = Pt(11)
    year_run.font.color.rgb = RGBColor(102, 126, 234)
    
    institution_p = doc.add_paragraph(institution)
    institution_run = institution_p.runs[0]
    institution_run.font.size = Pt(11)
    institution_run.font.color.rgb = RGBColor(118, 75, 162)
    institution_run.italic = True

def main():
    # Installer les dépendances
    if not install_dependencies():
        return 1
    
    # Générer le document Word
    if not generate_docx():
        return 1
    
    print("\n" + "="*50)
    print("CV Word généré avec succès!")
    print("Fichier: /vercel/sandbox/cv_youness_harakat.docx")
    print("="*50)
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
