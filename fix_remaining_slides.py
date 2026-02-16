#!/usr/bin/env python3
"""
Script pour corriger les dimensions des slides restantes
"""

import os
import re
from pathlib import Path

def fix_slide_dimensions(content):
    """Corrige les dimensions des slides"""
    
    # Remplacer les containers trop grands
    content = re.sub(
        r'width:\s*72vw;\s*height:\s*64vh;\s*max-width:\s*1400px',
        'width: 85vw;\n            height: 80vh;\n            max-width: 1100px',
        content
    )
    
    # Autres patterns
    content = re.sub(r'width:\s*72vw', 'width: 85vw', content)
    content = re.sub(r'height:\s*64vh', 'height: 80vh', content)
    content = re.sub(r'max-width:\s*1400px', 'max-width: 1100px', content)
    
    # Réduire les paddings trop grands
    content = re.sub(r'padding:\s*20px\s*30px', 'padding: 15px 25px', content)
    content = re.sub(r'padding:\s*3vh\s*4vw', 'padding: 2vh 3vw', content)
    content = re.sub(r'padding:\s*4vh\s*3vw', 'padding: 3vh 2.5vw', content)
    
    return content

def process_html_file(filepath, slide_number):
    """Traite un fichier HTML spécifique"""
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Corriger les dimensions
        fixed_content = fix_slide_dimensions(content)
        
        # Sauvegarder uniquement si des changements ont été faits
        if content != fixed_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(fixed_content)
            print(f"[FIXED] Slide {slide_number}")
            return True
        else:
            print(f"[OK] Slide {slide_number}")
            return False
            
    except Exception as e:
        print(f"[ERROR] Slide {slide_number}: {e}")
        return False

def main():
    """Fonction principale"""
    
    base_path = Path(__file__).parent
    
    # Slides à corriger (16, 17, 18, 19 et suivantes)
    slides_to_fix = [
        ("SESSION_1_COMPRENDRE/PARTIE_3_GENERATION_TOKENS/slides/slide_16_comparaison_5_temperatures_v2.html", 16),
        ("SESSION_1_COMPRENDRE/PARTIE_3_GENERATION_TOKENS/slides/slide_16_interactive_temperature_topk_v2.html", 16),
        ("SESSION_1_COMPRENDRE/PARTIE_3_GENERATION_TOKENS/slides/slide_17_visualisation_topk_v2.html", 17),
        ("SESSION_1_COMPRENDRE/PARTIE_3_GENERATION_TOKENS/slides/slide_18_guide_usage_metier_v2.html", 18),
        ("SESSION_1_COMPRENDRE/PARTIE_3_GENERATION_TOKENS/slides/slide_19_matrice_temperature_metier_v2.html", 19),
        ("SESSION_1_COMPRENDRE/PARTIE_4_USAGES_METIERS/slides/slide_20_bonnes_pratiques_prompting_v2.html", 20),
        ("SESSION_1_COMPRENDRE/PARTIE_4_USAGES_METIERS/slides/slide_21_techniques_avancees_prompting_v2.html", 21),
        ("SESSION_1_COMPRENDRE/PARTIE_4_USAGES_METIERS/slides/slide_22_usages_temperature_basse_v2.html", 22),
        ("SESSION_1_COMPRENDRE/PARTIE_4_USAGES_METIERS/slides/slide_23_usages_temperature_moyenne_v2.html", 23),
        ("SESSION_1_COMPRENDRE/PARTIE_4_USAGES_METIERS/slides/slide_24_usages_temperature_haute_v2.html", 24),
        ("SESSION_1_COMPRENDRE/PARTIE_5_SYNTHESE/slides/slide_36_transformation_mindset_v2.html", 26),
        ("SESSION_1_COMPRENDRE/PARTIE_5_SYNTHESE/slides/slide_37_action_question_v2.html", 27),
        ("SESSION_1_COMPRENDRE/PARTIE_5_SYNTHESE/slides/slide_38_preview_session2_v2.html", 28),
        ("SESSION_1_COMPRENDRE/PARTIE_5_SYNTHESE/slides/slide_39_pause_cafe_v2.html", 29),
        ("SESSION_1_COMPRENDRE/PARTIE_5_SYNTHESE/slides/slide_40_merci_fin_session1_v2.html", 30),
    ]
    
    print("Correction des dimensions des slides restantes...")
    print("=" * 50)
    
    fixed_count = 0
    
    for slide_path, slide_num in slides_to_fix:
        full_path = base_path / slide_path
        if full_path.exists():
            if process_html_file(str(full_path), slide_num):
                fixed_count += 1
        else:
            print(f"[NOT FOUND] Slide {slide_num}")
    
    print("\n" + "=" * 50)
    print(f"Résumé: {fixed_count} slides corrigées")
    print("\nToutes les slides devraient maintenant s'afficher mieux à 100% de zoom !")

if __name__ == "__main__":
    main()