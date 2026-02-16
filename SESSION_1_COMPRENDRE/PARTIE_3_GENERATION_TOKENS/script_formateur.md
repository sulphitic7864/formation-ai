# 🎭 SCRIPT FORMATEUR - PARTIE 3 : GÉNÉRATION DE TOKENS
## 10 minutes pour donner le contrôle aux participants
### Le thermostat de la créativité

---

## ⏱️ TIMING GLOBAL : 10 MINUTES

```
17:00 - 20:00 : La prédiction statistique (3 min)
20:00 - 24:00 : La température expliquée (4 min)
24:00 - 27:00 : Top-K et Top-P (3 min)
```

---

## 🎬 MINUTE 17:00 - 20:00 : LA PRÉDICTION STATISTIQUE

### [SLIDE 13 : Le mécanisme de prédiction]

**[Ton : Pédagogue enthousiaste, comme révéler un tour de magie]**

"Maintenant que vous savez COMMENT l'IA analyse le contexte avec ses 96 mécanismes d'attention...

**[Pause, sourire complice]**

...découvrons comment elle CHOISIT ses mots !

**[Geste : mimer un choix entre plusieurs options]**

### [SLIDE 14 : Visualisation des probabilités]

Imaginez... L'IA vient d'analyser 'Le directeur financier analyse les...'

**[Pointer l'écran - barres de probabilités animées]**

Elle voit :
- 'résultats' → 45% de chances
- 'données' → 25% de chances  
- 'chiffres' → 20% de chances
- 'comptes' → 10% de chances

**[Ton mystérieux]**

Mais comment choisit-elle ? C'est là que ça devient FASCINANT...

### [DÉMO 3 : Prédiction en direct]

**[Ouvrir OpenAI Playground]**

Regardez en temps réel...

**[Taper lentement]**
```
Le chiffre d'affaires de Prime Analytics
```

**[Laisser l'IA compléter, observer les variations]**

Vous voyez ? Parfois 'augmente', parfois 's'élève', parfois 'progresse'...

**[Ton révélateur]**

L'IA lance les dés ! Mais pas n'importe comment..."

---

## 🎬 MINUTE 20:00 - 24:00 : LA TEMPÉRATURE EXPLIQUÉE

### [SLIDE 15 : Le thermostat de créativité]

**[Ton : Excité, comme partager un secret]**

"Voici votre nouveau SUPER-POUVOIR : la température !

**[Montrer le slider interactif]**

C'est EXACTEMENT comme le thermostat de votre bureau :
- Température 0 = Froid = Précis, factuel, répétitif
- Température 1 = Chaud = Créatif, surprenant, risqué

**[Manipuler le slider en direct]**

### [SLIDE 16 : Comparaison 5 températures]

Mais regardez la MAGIE en action...

### [DÉMO 4 : 5 températures sur même prompt] ⭐

**[Ton : Showman qui révèle]**

UN SEUL prompt, 5 températures différentes :

**[Préparer 5 onglets OpenAI avec températures : 0.1, 0.3, 0.5, 0.7, 0.9]**

```
Prompt identique dans chaque onglet :
"Écris l'objet d'un email pour annoncer les résultats Q4"
```

**[Cliquer rapidement sur chaque onglet - montrer les résultats]**

**T=0.1** : "Résultats Q4 2024 - Communication officielle"
**[Ton : Monotone]** "Froid, corporate, prévisible"

**T=0.3** : "Excellents résultats Q4 2024"  
**[Ton : Professionnel]** "Correct, safe, classique"

**T=0.5** : "Q4 2024 : Une performance remarquable"
**[Ton : Enthousiaste]** "Équilibré, engageant"

**T=0.7** : "🚀 Q4 exceptionnel : Tous les records battus !"
**[Ton : Excité]** "Créatif, mémorable !"

**T=0.9** : "🔥 Q4 légendaire : On a cassé la baraque !"
**[Ton : Surexcité puis inquiet]** "Peut-être... trop ?"

**[Pause dramatique, regarder l'audience]**

Vous venez de voir le MÊME cerveau IA... avec 5 personnalités différentes !

**[Pointer le slider]**

Et VOUS contrôlez le thermostat !"

---

## 🎬 MINUTE 24:00 - 27:00 : TOP-K ET TOP-P

### [SLIDE 17 : Visualisation Top-K]

**[Ton : Expert qui partage une astuce pro]**

"Mais attendez, il y a PLUS subtil encore...

**[Pointer le diagramme]**

Top-K = Limiter le vocabulaire de l'IA
- Top-K = 5 → Elle ne choisit que parmi les 5 mots les plus probables
- Top-K = 50 → Elle a 50 options

**[Métaphore gestuelle]**

C'est comme donner un dictionnaire :
- Petit dictionnaire = Précis mais limité
- Grand dictionnaire = Riche mais risqué

### [SLIDE 18 : Guide d'usage par métier]

### [DÉMO 5 : Impact Top-K]

**[Deux onglets : Top-K=5 vs Top-K=50]**

```
Prompt : "Créez un slogan pour notre nouvelle solution IA"
```

**Top-K=5** : "Votre IA de confiance"
**[Ton : Déçu]** "Correct mais... bof"

**Top-K=50** : "L'intelligence qui transforme vos impossibles en évidents"
**[Ton : Impressionné]** "Voilà ! Plus de choix = plus de créativité !"

### [SLIDE 19 : Matrice température/métier]

**[Ton : Conseil d'ami expert]**

Regardez ce guide PRATIQUE :

**[Pointer chaque case]**

- **Finance + Rapports** → T=0.2, Top-K=10
  "Précis, factuel, zéro risque"

- **Marketing + Campagne** → T=0.7, Top-K=40  
  "Créatif mais professionnel"

- **Innovation + Brainstorm** → T=0.9, Top-K=50
  "Libérez la créativité !"

**[Ton confidentiel]**

Notez ces paramètres... Ce sont vos réglages MAGIQUES !

**[Transition énergique]**

Maintenant que vous savez contrôler l'IA comme un chef d'orchestre...

Voyons ce que Sarah, Thomas, Julie et Marc en ont fait dans LEUR métier !"

---

## 📝 NOTES CRITIQUES POUR LE FORMATEUR

### Points d'attention
1. **La démo 4 (5 températures) est CRUCIALE** - L'impact visuel
2. **Laisser le temps de voir les différences** - Ne pas rusher
3. **Les métaphores doivent parler** - Thermostat, dés, dictionnaire
4. **Créer l'envie d'essayer** - "Vous aussi vous pouvez"
5. **Préparer le terrain pour les cas métiers**

### Gestion des réactions
- Si "c'est compliqué" : Revenir au thermostat
- Si "à quoi ça sert" : Teaser les cas métiers qui arrivent
- Si trop technique : "L'important c'est le contrôle"
- Si pas assez concret : "Sarah va vous montrer..."

### Phrases clés à marteler
- "La température = votre thermostat créatif"
- "Vous contrôlez la personnalité de l'IA"
- "Plus chaud = plus créatif"
- "C'est VOUS qui décidez"

### Indicateurs de succès
✓ Prise de notes sur les paramètres
✓ "Je veux essayer !" dans les regards
✓ Questions sur "quelle température pour..."
✓ Rires sur T=0.9
✓ Photos de la matrice métiers

---

## 🔄 TRANSITION VERS PARTIE 4

**[Ton : Prometteur et excitant]**

"Vous savez maintenant COMMENT l'IA fonctionne et comment la CONTRÔLER...

Mais ce que vous allez voir maintenant va vous INSPIRER !

Sarah a économisé 180k€ par an... Thomas a triplé sa productivité... Julie gère 10x plus de candidats...

Découvrons comment ILS ont utilisé ces super-pouvoirs !"

**[Clic vers Partie 4 - Cas métiers]**

---

*Script Partie 3 - Version finale*
*Timing : 10 minutes précises*
*Focus : Donner le contrôle*
*Dernière révision : 23/07/2025*