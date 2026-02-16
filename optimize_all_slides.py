#!/usr/bin/env python3
"""
Script pour optimiser toutes les slides v2 pour un affichage correct à 100% de zoom
"""

import os
import re
from pathlib import Path

# Dictionnaire des remplacements CSS
CSS_REPLACEMENTS = {
    # Container principal
    r'width:\s*95vw': 'width: 85vw',
    r'height:\s*90vh': 'height: 80vh',
    r'max-width:\s*1800px': 'max-width: 1400px',
    r'max-width:\s*2400px': 'max-width: 1600px',
    
    # Titres principaux
    r'font-size:\s*clamp\(3rem,\s*7vw,\s*6rem\)': 'font-size: clamp(1.8rem, 3.5vw, 3rem)',
    r'font-size:\s*clamp\(2\.5rem,\s*5vw,\s*4\.5rem\)': 'font-size: clamp(1.5rem, 3vw, 2.5rem)',
    r'font-size:\s*clamp\(2rem,\s*4vw,\s*3\.5rem\)': 'font-size: clamp(1.3rem, 2.5vw, 2.2rem)',
    r'font-size:\s*clamp\(3rem,\s*5vw,\s*4rem\)': 'font-size: clamp(1.8rem, 3vw, 2.5rem)',
    
    # Sous-titres
    r'font-size:\s*clamp\(1\.5rem,\s*3vw,\s*2\.5rem\)': 'font-size: clamp(1rem, 2vw, 1.8rem)',
    r'font-size:\s*clamp\(1\.2rem,\s*2\.5vw,\s*2rem\)': 'font-size: clamp(0.9rem, 1.8vw, 1.5rem)',
    
    # Textes
    r'font-size:\s*clamp\(1rem,\s*1\.8vw,\s*1\.6rem\)': 'font-size: clamp(0.85rem, 1.3vw, 1.2rem)',
    r'font-size:\s*clamp\(1rem,\s*2vw,\s*1\.8rem\)': 'font-size: clamp(0.85rem, 1.4vw, 1.3rem)',
    
    # Paddings avec vh/vw
    r'padding:\s*5vh\s*5vw': 'padding: 30px 40px',
    r'padding:\s*4vh\s*4vw': 'padding: 25px 35px',
    r'padding:\s*3vh\s*3vw': 'padding: 20px 30px',
    r'padding:\s*3vh\s*4vw': 'padding: 20px 30px',
    r'padding:\s*2vh\s*2vw': 'padding: 15px 20px',
    
    # Marges
    r'margin-bottom:\s*5vh': 'margin-bottom: 35px',
    r'margin-bottom:\s*4vh': 'margin-bottom: 30px',
    r'margin-bottom:\s*3vh': 'margin-bottom: 25px',
    r'margin-bottom:\s*2vh': 'margin-bottom: 20px',
    
    # Gaps
    r'gap:\s*5vw': 'gap: 40px',
    r'gap:\s*4vw': 'gap: 35px',
    r'gap:\s*3vw': 'gap: 30px',
    r'gap:\s*2vw': 'gap: 20px',
    
    # Font sizes absolues trop grandes
    r'font-size:\s*[456]rem': lambda m: f'font-size: {float(m.group().split(":")[1].strip()[:-3]) * 0.7:.1f}rem',
    r'font-size:\s*[456]\.5rem': lambda m: f'font-size: {float(m.group().split(":")[1].strip()[:-3]) * 0.7:.1f}rem',
}

# Patterns additionnels pour des cas spécifiques
ADDITIONAL_PATTERNS = [
    # Réduire les grandes valeurs vh
    (r'(\d+)vh', lambda m: f'{int(int(m.group(1)) * 0.8)}vh' if int(m.group(1)) > 10 else m.group()),
    # Réduire les grandes valeurs vw  
    (r'(\d+)vw', lambda m: f'{int(int(m.group(1)) * 0.85)}vw' if int(m.group(1)) > 10 else m.group()),
]

def optimize_css_in_file(content):
    """Applique toutes les optimisations CSS au contenu"""
    
    # Appliquer les remplacements simples
    for pattern, replacement in CSS_REPLACEMENTS.items():
        if callable(replacement):
            content = re.sub(pattern, replacement, content, flags=re.IGNORECASE)
        else:
            content = re.sub(pattern, replacement, content, flags=re.IGNORECASE)
    
    # Appliquer les patterns additionnels
    for pattern, replacement in ADDITIONAL_PATTERNS:
        content = re.sub(pattern, replacement, content)
    
    return content

def should_skip_file(filepath):
    """Détermine si un fichier doit être ignoré"""
    filename = os.path.basename(filepath)
    
    # Ignorer les fichiers déjà optimisés
    if '_optimized.html' in filename:
        return True
    
    # Ignorer les fichiers non v2
    if not filename.endswith('_v2.html'):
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
    
    base_path = Path(__file__).parent
    
    # Compter les fichiers
    total_files = 0
    optimized_files = 0
    
    # Sessions à traiter
    sessions = [
        'SESSION_1_COMPRENDRE',
        'SESSION_2_MAITRISER'
    ]
    
    print("Optimisation des slides pour zoom 100%...")
    print("=" * 50)
    
    for session in sessions:
        session_path = base_path / session
        if not session_path.exists():
            print(f"[X] Session non trouvee: {session}")
            continue
            
        print(f"\n{session}:")
        print("-" * 30)
        
        # Parcourir tous les fichiers HTML
        for html_file in session_path.rglob('slide*_v2.html'):
            total_files += 1
            if process_html_file(str(html_file)):
                optimized_files += 1
    
    print("\n" + "=" * 50)
    print(f"Resume: {optimized_files}/{total_files} fichiers optimises")
    
    if optimized_files > 0:
        print("\n[OK] Les slides devraient maintenant s'afficher correctement a 100% de zoom!")
    
if __name__ == "__main__":
    main()