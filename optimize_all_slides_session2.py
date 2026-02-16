#!/usr/bin/env python3
"""
Script pour optimiser toutes les slides de SESSION_2 pour un affichage correct à 100% de zoom
"""

import os
import re
from pathlib import Path

# Dictionnaire des remplacements CSS - même logique que pour SESSION_1
CSS_REPLACEMENTS = {
    # Container principal
    r'width:\s*95vw': 'width: 85vw',
    r'height:\s*90vh': 'height: 80vh',
    r'max-width:\s*1800px': 'max-width: 1400px',
    r'max-width:\s*2400px': 'max-width: 1600px',
    r'max-width:\s*1200px': 'max-width: 1000px',
    r'max-width:\s*1000px': 'max-width: 900px',
    
    # Containers principaux
    r'\.main-container\s*\{[^}]*max-width:\s*1200px': lambda m: m.group().replace('1200px', '900px'),
    r'\.main-container\s*\{[^}]*max-width:\s*1000px': lambda m: m.group().replace('1000px', '850px'),
    
    # Titres principaux
    r'font-size:\s*clamp\(3rem,\s*7vw,\s*6rem\)': 'font-size: clamp(1.8rem, 3.5vw, 3rem)',
    r'font-size:\s*clamp\(2\.5rem,\s*5vw,\s*4\.5rem\)': 'font-size: clamp(1.5rem, 3vw, 2.5rem)',
    r'font-size:\s*clamp\(2rem,\s*4vw,\s*3\.5rem\)': 'font-size: clamp(1.3rem, 2.5vw, 2.2rem)',
    r'font-size:\s*clamp\(3rem,\s*5vw,\s*4rem\)': 'font-size: clamp(1.8rem, 3vw, 2.5rem)',
    r'font-size:\s*3\.5rem': 'font-size: 2.5rem',
    r'font-size:\s*3rem': 'font-size: 2.2rem',
    r'font-size:\s*2\.5rem': 'font-size: 1.8rem',
    
    # Sous-titres
    r'font-size:\s*clamp\(1\.5rem,\s*3vw,\s*2\.5rem\)': 'font-size: clamp(1rem, 2vw, 1.8rem)',
    r'font-size:\s*clamp\(1\.2rem,\s*2\.5vw,\s*2rem\)': 'font-size: clamp(0.9rem, 1.8vw, 1.5rem)',
    r'font-size:\s*2rem': 'font-size: 1.5rem',
    r'font-size:\s*1\.8rem': 'font-size: 1.3rem',
    r'font-size:\s*1\.5rem': 'font-size: 1.2rem',
    
    # Textes
    r'font-size:\s*clamp\(1rem,\s*1\.8vw,\s*1\.6rem\)': 'font-size: clamp(0.85rem, 1.3vw, 1.2rem)',
    r'font-size:\s*clamp\(1rem,\s*2vw,\s*1\.8rem\)': 'font-size: clamp(0.85rem, 1.4vw, 1.3rem)',
    r'font-size:\s*1\.3rem': 'font-size: 1.1rem',
    r'font-size:\s*1\.2rem': 'font-size: 1rem',
    r'font-size:\s*1\.1rem': 'font-size: 0.95rem',
    
    # Paddings avec vh/vw
    r'padding:\s*60px': 'padding: 40px',
    r'padding:\s*50px': 'padding: 35px',
    r'padding:\s*40px': 'padding: 30px',
    r'padding:\s*0\s*60px': 'padding: 0 40px',
    r'padding:\s*0\s*50px': 'padding: 0 35px',
    r'padding:\s*0\s*40px': 'padding: 0 30px',
    
    # Marges
    r'margin-bottom:\s*60px': 'margin-bottom: 40px',
    r'margin-bottom:\s*50px': 'margin-bottom: 35px',
    r'margin-bottom:\s*40px': 'margin-bottom: 30px',
    
    # Gaps
    r'gap:\s*60px': 'gap: 40px',
    r'gap:\s*50px': 'gap: 35px',
    r'gap:\s*40px': 'gap: 30px',
    
    # Font sizes absolues trop grandes (4rem et plus)
    r'font-size:\s*[456]rem': lambda m: f'font-size: {float(m.group().split(":")[1].strip()[:-3]) * 0.7:.1f}rem',
    r'font-size:\s*[456]\.5rem': lambda m: f'font-size: {float(m.group().split(":")[1].strip()[:-3]) * 0.7:.1f}rem',
}

def optimize_css_in_file(content):
    """Applique toutes les optimisations CSS au contenu"""
    
    # Appliquer les remplacements simples
    for pattern, replacement in CSS_REPLACEMENTS.items():
        if callable(replacement):
            content = re.sub(pattern, replacement, content, flags=re.IGNORECASE)
        else:
            content = re.sub(pattern, replacement, content, flags=re.IGNORECASE)
    
    return content

def should_skip_file(filepath):
    """Détermine si un fichier doit être ignoré"""
    filename = os.path.basename(filepath)
    
    # Ignorer les fichiers déjà optimisés
    if '_optimized.html' in filename:
        return True
    
    # Traiter tous les fichiers slide*.html
    if not filename.startswith('slide') or not filename.endswith('.html'):
        return True
        
    return False

def process_html_file(filepath):
    """Traite un fichier HTML pour optimiser son CSS"""
    
    if should_skip_file(filepath):
        return False
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Optimiser le CSS
        optimized_content = optimize_css_in_file(content)
        
        # Sauvegarder uniquement si des changements ont été faits
        if content != optimized_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(optimized_content)
            print(f"[OK] Optimise: {os.path.basename(filepath)}")
            return True
        else:
            print(f"[-] Deja optimal: {os.path.basename(filepath)}")
            return False
            
    except Exception as e:
        print(f"[ERREUR] sur {filepath}: {e}")
        return False

def main():
    """Fonction principale"""
    
    base_path = Path(__file__).parent / "SESSION_2_MAITRISER"
    
    if not base_path.exists():
        print(f"[ERREUR] Le dossier SESSION_2_MAITRISER n'existe pas")
        return
    
    # Compter les fichiers
    total_files = 0
    optimized_files = 0
    
    print("Optimisation des slides SESSION_2 pour zoom 100%...")
    print("=" * 50)
    
    # Parcourir tous les fichiers HTML
    for html_file in base_path.rglob('slide*.html'):
        total_files += 1
        partie = html_file.parent.parent.name
        if partie not in printed_parties:
            print(f"\n{partie}:")
            print("-" * 30)
            printed_parties.add(partie)
        
        if process_html_file(str(html_file)):
            optimized_files += 1
    
    print("\n" + "=" * 50)
    print(f"Resume: {optimized_files}/{total_files} fichiers optimises")
    
    if optimized_files > 0:
        print("\n[OK] Les slides de SESSION_2 devraient maintenant s'afficher correctement a 100% de zoom!")

# Pour tracker les parties affichées
printed_parties = set()
    
if __name__ == "__main__":
    main()