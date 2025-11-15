#!/usr/bin/env python3
"""
Script pour générer un CV professionnel en PDF
Utilise weasyprint pour convertir HTML en PDF
"""

import subprocess
import sys
import os

def install_dependencies():
    """Installe les dépendances nécessaires"""
    print("Installation des dépendances...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "weasyprint"])
        print("✓ Dépendances installées avec succès")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Erreur lors de l'installation des dépendances: {e}")
        return False

def generate_pdf(html_file, output_file):
    """Génère un PDF à partir d'un fichier HTML"""
    try:
        from weasyprint import HTML
        
        print(f"Génération du PDF depuis {html_file}...")
        HTML(filename=html_file).write_pdf(output_file)
        print(f"✓ PDF généré avec succès: {output_file}")
        return True
    except Exception as e:
        print(f"✗ Erreur lors de la génération du PDF: {e}")
        return False

def main():
    # Chemins des fichiers
    html_file = "/vercel/sandbox/cv_youness_harakat.html"
    pdf_file = "/vercel/sandbox/cv_youness_harakat.pdf"
    
    # Vérifier que le fichier HTML existe
    if not os.path.exists(html_file):
        print(f"✗ Erreur: Le fichier {html_file} n'existe pas")
        return 1
    
    # Installer les dépendances
    if not install_dependencies():
        return 1
    
    # Générer le PDF
    if not generate_pdf(html_file, pdf_file):
        return 1
    
    print("\n" + "="*50)
    print("CV généré avec succès!")
    print(f"Fichier HTML: {html_file}")
    print(f"Fichier PDF: {pdf_file}")
    print("="*50)
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
