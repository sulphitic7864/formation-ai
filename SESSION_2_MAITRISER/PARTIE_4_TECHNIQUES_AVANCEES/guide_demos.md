# GUIDE DES DÉMONSTRATIONS - TECHNIQUES AVANCÉES
## Partie 4 : Prompts à copier-coller pour les démos

### DÉMO 1 : CHAIN-OF-THOUGHT (Slide 67)
#### Optimisation Supply Chain

**Prompt basique (à éviter) :**
```
Comment réduire nos coûts logistiques ?
```

**Prompt Chain-of-Thought (à utiliser) :**
```
Tu es un expert en supply chain et lean management avec 20 ans d'expérience.

Contexte : Entreprise e-commerce, 50M€ CA, 3 entrepôts, 15 transporteurs, coûts logistiques = 18% du CA (vs 12% marché).

Analyse étape par étape notre supply chain :

1. DIAGNOSTIC : Identifie et quantifie chaque poste de coût
   - Stockage (m², température, manutention)
   - Transport (premier/dernier km, express/standard)
   - Retours (taux, coût unitaire, process)
   - Emballage et préparation

2. BENCHMARK : Compare avec les best practices du secteur

3. CALCUL D'IMPACT : Pour chaque poste, calcule :
   - Coût actuel en € et % du CA
   - Potentiel d'économie réaliste
   - Investissement nécessaire
   - ROI sur 12 mois

4. PRIORISATION : Classe les actions par :
   - Quick wins (< 1 mois, < 10K€ invest)
   - Moyen terme (3-6 mois)
   - Transformation (6-12 mois)

5. PLAN D'ACTION : Pour le TOP 3, détaille :
   - Actions concrètes semaine par semaine
   - KPIs de suivi
   - Risques et mitigation

Formate la réponse en tableau de bord exécutif.
```

---

### DÉMO 2 : FEW-SHOT LEARNING (Slide 69)
#### Personnalisation d'emails par persona

**Prompt avec exemples :**
```
Tu es un expert en communication B2B. Voici comment nous personnalisons nos emails selon les personas :

EXEMPLE 1 - Email pour CFO :
"Objet : ROI garanti de 250% sur votre investissement data
Monsieur le Directeur Financier,
Les chiffres parlent : nos clients constatent une réduction moyenne de 23% de leurs coûts opérationnels en 6 mois.
Tableau détaillé en PJ avec projections financières sur 3 ans.
Cordialement"

EXEMPLE 2 - Email pour CMO :
"Objet : 🚀 Transformez vos insights clients en croissance explosive !
Hello Sophie,
Imaginez prédire les tendances 3 mois à l'avance... C'est ce que fait L'Oréal avec notre solution !
Découvrez leur success story en vidéo (2 min) : [lien]
On se fait un café virtuel pour en parler ?
À très vite !"

EXEMPLE 3 - Email pour CTO :
"Objet : Architecture API-first scalable - Benchmark tech inclus
Bonjour Thomas,
Stack : Python/FastAPI + Kubernetes. Latence < 100ms. 99.9% uptime.
Doc technique complète : [lien GitHub]
Démo environnement sandbox disponible.
Disponible pour un deep-dive technique ?
Best"

Maintenant, écris un email pour un CDO (Chief Data Officer) d'une banque qui cherche à améliorer sa gouvernance data. Respecte le même niveau de personnalisation.
```

---

### DÉMO 3 : PROMPT CHAINING (Slide 70)
#### Stratégie de croissance complète

**Chaîne de 3 prompts :**

**Prompt 1 - Analyse :**
```
Analyse les performances commerciales de cette entreprise SaaS B2B :
- CA 2024 : 5M€ (+12% vs 2023)
- Clients : 150 entreprises
- Panier moyen : 33K€/an
- Churn : 18%
- CAC : 8K€
- LTV : 95K€

Identifie les 3 principaux leviers de croissance avec leur potentiel chiffré.
```

**Prompt 2 - Opportunités (utilise la réponse du Prompt 1) :**
```
Basé sur ton analyse précédente, développe les 3 opportunités identifiées :

Pour chaque opportunité :
1. Segment de marché cible précis
2. Proposition de valeur différenciante  
3. Canaux d'acquisition prioritaires
4. Investissement nécessaire
5. Timeline de déploiement
6. CA additionnel projeté sur 12 mois

Sois ultra-spécifique et actionnable.
```

**Prompt 3 - Plan d'action (utilise les réponses 1 et 2) :**
```
Transforme les opportunités identifiées en plan d'action opérationnel :

Crée un planning sur 90 jours avec :
- Semaines 1-2 : Quick wins et setup
- Semaines 3-6 : Lancement pilotes
- Semaines 7-12 : Scale et optimisation

Pour chaque phase :
- Actions concrètes par équipe (Sales, Marketing, Product, CS)
- Budget alloué
- KPIs de succès
- Points de décision go/no-go

Formate en roadmap visuelle avec jalons clés.
```

---

### DÉMO 4 : COMBO ULTIME (Slide 71)
#### Le Super Prompt qui combine tout

```
Tu es un Strategic Advisor spécialisé en transformation digitale retail avec 15 ans d'expérience chez McKinsey.

CONTEXTE :
- Entreprise : Chaîne retail mode, 500 magasins Europe
- CA 2024 : 800M€ (-15% vs 2023)
- Marge : 42% (vs 48% en 2022)
- Stock : 120M€ (+30% vs N-1)
- NPS : 62 (-8 points)
- Digital : 18% du CA (vs 35% marché)

ANALYSE EN PENSANT ÉTAPE PAR ÉTAPE :

1. DIAGNOSTIC 360° :
   - Analyse SWOT quantifiée
   - Benchmark vs TOP 3 concurrents
   - Customer journey pain points

2. STRATÉGIE DE TRANSFORMATION :
   Développe 3 scénarios basés sur ces exemples réussis :
   
   EXEMPLE ZARA : Full integration digital/magasin
   - App = personal shopper
   - Stock unifié temps réel
   - Click&Collect < 2h
   → +40% CA digital, -25% stock
   
   EXEMPLE SEPHORA : Experience-first
   - Beauty advisors virtuels
   - Réalité augmentée
   - Communauté engagée
   → NPS 85, +50% panier moyen
   
   EXEMPLE DECATHLON : Data-driven everything
   - Prix dynamiques IA
   - Assortiment local ML
   - Supply chain prédictive
   → Marge +6 points, rotation stock x2

3. ROADMAP EXÉCUTIVE :
   - Quick wins 30 jours
   - Transformations 6 mois  
   - Vision 18 mois

4. BUSINESS CASE :
   - Investissements par phase
   - ROI projeté
   - Break-even point

FORMAT : Dashboard C-Level avec executive summary + détails par workstream

[Utilise ce format pour créer une vraie stratégie actionnable qui fera dire "WOW" au COMEX]
```

---

## CONSEILS POUR LES DÉMOS

### Timing
- Lire le prompt : 20 secondes
- Montrer la réponse : 30 secondes
- Commenter les points clés : 10 secondes

### Si démo live
- Avoir les prompts dans un doc à côté
- Copier-coller rapidement
- Si bug : "L'IA réfléchit... comme nous avec ces sujets complexes !"

### Points à souligner
- La STRUCTURE des réponses
- La PROFONDEUR d'analyse
- Les CHIFFRES concrets
- L'ACTIONNABILITÉ immédiate

### Phrases d'impact
- "Voyez la différence de profondeur !"
- "C'est votre consultant IA personnel !"
- "Imaginez ça automatisé dans vos process !"