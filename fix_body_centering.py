#!/usr/bin/env python3
"""
Script pour corriger le problème de centrage des slides
"""

import os
import re
from pathlib import Path

def fix_body_centering(content):
    """Corrige le centrage du body dans le contenu HTML"""
    
    # Corriger width: 85vw vers width: 100vw
    content = re.sub(r'width:\s*85vw', 'width: 100vw', content)
    
    # Corriger height: 80vh vers height: 100vh  
    content = re.sub(r'height:\s*80vh', 'height: 100vh', content)
    
    return content

def process_html_file(filepath):
    """Traite un fichier HTML pour corriger le centrage"""
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Corriger le centrage
        fixed_content = fix_body_centering(content)
        
        # Sauvegarder uniquement si des changements ont été faits
        if content != fixed_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(fixed_content)
            print(f"[FIXED] {os.path.basename(filepath)}")
            return True
        else:
            print(f"[OK] {os.path.basename(filepath)}")
            return False
            
    except Exception as e:
        print(f"[ERROR] {filepath}: {e}")
        return False

def main():
    """Fonction principale"""
    
    base_path = Path(__file__).parent
    
    # Compter les fichiers
    total_files = 0
    fixed_files = 0
    
    print("Correction du centrage des slides...")
    print("=" * 50)
    
    # SESSION 1
    session1_path = base_path / "SESSION_1_COMPRENDRE"
    if session1_path.exists():
        print("\nSESSION 1:")
        for html_file in session1_path.rglob('slide*_v2.html'):
            total_files += 1
            if process_html_file(str(html_file)):
                fixed_files += 1
    
    print("\n" + "=" * 50)
    print(f"Résumé: {fixed_files}/{total_files} fichiers corrigés")
    print("\nLes slides devraient maintenant être centrées correctement !")

if __name__ == "__main__":
    main()