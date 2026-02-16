# 🎮 DÉMONSTRATIONS - PARTIE 2 : MÉCANISME D'ATTENTION
## Guide pratique pour les démonstrations du cœur technique

---

## 📋 VUE D'ENSEMBLE

Cette partie contient **2 démonstrations majeures** qui créent le moment "AHA!" :
1. **DÉMO 1** : Ambiguïté "banque" (minute 06:00)
2. **DÉMO 2** : Visualisation attention en temps réel (minute 11:00)

---

## 🎯 DÉMO 1 : AMBIGUÏTÉ "BANQUE" (Minute 06:00)

### Objectif
Montrer concrètement les limites de l'ancienne IA face à l'ambiguïté.

### Configuration OpenAI Playground
```
Mode : Chat
Model : GPT-3.5-turbo (ou GPT-4)
Temperature : 0.7
Max tokens : 50
```

### Déroulement détaillé

#### 1. PRÉPARER LE CONTEXTE (30 sec)
**Script :**
"Regardons ce qui se passait avec l'ancienne IA..."

**Actions :**
1. Ouvrir OpenAI Playground (déjà pré-ouvert)
2. Vérifier les paramètres
3. Effacer l'historique si nécessaire

#### 2. TAPER LE PROMPT AMBIGU (30 sec)
```
Prompt exact :
Complète cette phrase : Je vais à la banque
```

**Important :**
- Taper LENTEMENT pour créer le suspense
- S'arrêter après "banque"
- Regarder l'audience : "Vous voyez le problème ?"

#### 3. LANCER LA GÉNÉRATION (30 sec)
**Actions :**
1. Cliquer sur Submit
2. Laisser l'IA générer plusieurs complétions
3. Montrer la variété des réponses

**Résultats attendus :**
- "Je vais à la banque pour retirer de l'argent"
- "Je vais à la banque pour m'asseoir au bord de la rivière"
- "Je vais à la banque avec mes documents"

#### 4. ANALYSER L'ÉCHEC (30 sec)
**Script :**
"Vous voyez ? L'IA propose tout et n'importe quoi ! Elle devine..."

**Gestes :**
- Pointer les différentes interprétations
- Hausser les épaules
- Expression de frustration

### Plan B si problème
- Avoir des screenshots des résultats
- Expliquer : "Normalement on verrait..."
- Continuer avec la narration

### Points clés
✅ Montrer la CONFUSION de l'IA
✅ Créer la FRUSTRATION
✅ Préparer le terrain pour la SOLUTION

---

## 🎯 DÉMO 2 : VISUALISATION ATTENTION (Minute 11:00)

### Objectif
Montrer visuellement comment le mécanisme d'attention résout l'ambiguïté.

### Matériel
- **Slide 9** : Heatmap interactive pré-chargée
- Pas besoin d'internet (tout est dans la slide)

### Déroulement détaillé

#### 1. INTRODUIRE LA VISUALISATION (30 sec)
**Script :**
"Maintenant, regardez comment l'attention transforme tout..."

**Actions :**
1. Passer à la slide 9
2. Laisser l'animation se charger
3. Pointer la phrase exemple

#### 2. DÉMONSTRATION INTERACTIVE (2 min)
**Phrase exemple :**
"Le directeur financier analyse les résultats du trimestre"

**Étape 1 : Cliquer sur "résultats"**
```
Actions :
1. Cliquer sur le mot "résultats"
2. Observer les connexions qui s'illuminent
3. Pointer les liens forts :
   - résultats ↔ financier (rouge vif)
   - résultats ↔ analyse (orange)
   - résultats ↔ trimestre (jaune)
```

**Script :**
"Regardez ! 'Résultats' s'allume avec 'financier' - l'IA comprend : résultats FINANCIERS !"

**Étape 2 : Cliquer sur "directeur"**
```
Actions :
1. Cliquer sur "directeur"
2. Montrer les nouvelles connexions
3. Expliquer la hiérarchie des liens
```

**Script :**
"Et maintenant... 'directeur' + 'financier' = CFO ! L'IA a compris le rôle !"

#### 3. RETOUR À L'AMBIGUÏTÉ (1 min)
**Actions :**
1. Passer à la slide 10
2. Montrer l'évolution de la phrase
3. Activer l'animation d'ajout de contexte

**Script :**
"Reprenons notre phrase piège..."

**Animation :**
- "Je vais à la banque" → ambiguë
- Ajout : "pour retirer de l'argent" → contexte
- Connexions s'illuminent → résolu !

#### 4. MOMENT "AHA!" (30 sec)
**Script :**
"BOOM ! Plus d'ambiguïté ! Le contexte éclaire tout !"

**Actions :**
- Pause dramatique
- Observer les réactions
- Sourire satisfait

### Interactions possibles

#### Si demande de voir d'autres mots :
- Cliquer sur n'importe quel mot
- La matrice s'adapte automatiquement
- Expliquer les scores d'attention (0-5)

#### Si question sur les couleurs :
- Plus c'est rouge = plus c'est lié
- Gris = peu ou pas de lien
- Les chiffres = force de l'attention

### Points d'attention critiques

1. **Laisser le temps** de voir les animations
2. **Pointer physiquement** les connexions
3. **Verbaliser** ce que l'IA "comprend"
4. **Créer l'émerveillement** pas à pas

### Indicateurs de succès

✅ "Aaah !" audibles
✅ Hochements de tête
✅ Photos de la slide
✅ Questions sur "comment ça marche"
✅ Engagement total

---

## 🔧 CONFIGURATION TECHNIQUE OPTIMALE

### Avant la session
1. **OpenAI Playground**
   - Onglet 1 : Démo ambiguïté
   - Historique effacé
   - Paramètres vérifiés

2. **Slides interactives**
   - Pré-charger slides 9 et 10
   - Tester les clics
   - Vérifier les animations

3. **Backup**
   - Screenshots de tous les résultats
   - Slides en PDF si besoin

### Gestion du temps
```
06:00-07:00 : Démo 1 (Ambiguïté)
11:00-13:00 : Démo 2 (Visualisation)
Total : 3 minutes de démos pures
```

---

## 💡 ASTUCES PRO

### Pour maximiser l'impact

1. **Créer le contraste**
   - Démo 1 = Frustration
   - Démo 2 = Révélation
   - Le contraste crée l'impact

2. **Utiliser le silence**
   - Après "l'IA ne comprend rien"
   - Pendant les animations
   - Avant les révélations

3. **Engager physiquement**
   - Pointer l'écran
   - Mimer les connexions
   - Utiliser tout l'espace

### Phrases clés à retenir

- "Regardez ce qui se passe..."
- "L'IA voit TOUT en même temps"
- "Chaque mot parle aux autres"
- "Le contexte éclaire tout"
- "C'est ÇA, l'attention !"

---

## 🚨 TROUBLESHOOTING

### Si OpenAI Playground bug
→ "Voici ce qu'on verrait normalement" + screenshot

### Si animations trop rapides
→ Recliquer sur le même mot pour refaire

### Si confusion sur la heatmap
→ Utiliser la métaphore de la chaleur

### Si scepticisme
→ "C'est simplifié, mais le principe est exact"

---

*Guide démonstrations Partie 2 - Focus technique*
*Durée : 12 minutes totales, 3 minutes de démos*
*Objectif : Créer le "AHA moment"*