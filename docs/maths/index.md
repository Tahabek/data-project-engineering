# 01 · Rappels mathématiques

<div class="dpe-banner"><span>FOUNDATIONS · STATISTICS</span><strong>Comprendre avant de calculer.</strong><p>Les statistiques permettent de résumer les données, mesurer leur dispersion, détecter les anomalies et raisonner sous incertitude.</p></div>

## 1. Pourquoi ces rappels ?

Un tableau de 100 000 lignes ne dit pas immédiatement ce qui est normal ou rare. Une moyenne résume un niveau global ; une médiane décrit un centre robuste ; un écart-type mesure la dispersion ; les quartiles aident à repérer les extrêmes ; les probabilités conditionnelles permettent de comparer des sous-populations.

<div class="dpe-topic-grid" markdown="1">

- [**Moyenne, médiane, mode**](centre.md) — choix du bon indicateur.
- [**Variance, écart-type et quartiles**](dispersion.md) — dispersion et IQR.
- [**Probabilités conditionnelles**](probabilites.md) — arbre pondéré, Bayes.
- [**Corrélation et interprétation**](correlation.md) — relation et causalité.

</div>

## 2. Avant de calculer

| Type de variable | Exemple | Indicateurs adaptés |
|---|---|---|
| Quantitative continue | Durée, température | Moyenne, médiane, écart-type |
| Quantitative discrète | Nombre de commandes | Moyenne, médiane, fréquences |
| Qualitative nominale | Ville, catégorie | Mode, proportions |
| Qualitative ordinale | Satisfaction 1 à 5 | Médiane, proportions, distribution |

Un numéro de client est un identifiant, pas une mesure numérique. Ne calculez pas sa moyenne.

!!! tip "Objectif"
    Savoir expliquer chaque indicateur et justifier son utilisation dans son propre projet, sans imposer de dataset commun.

## 3. Parcours conseillé

Pour chaque notion : comprendre la définition, refaire un calcul à la main, manipuler la simulation, exécuter le code, puis répondre aux exercices corrigés. Réutiliser ensuite les mêmes méthodes dans le [cycle Data](../cycle/index.md).

| Notion | Application directe |
|---|---|
| Moyenne et médiane | Imputation, KPI, distribution asymétrique |
| Q1, Q3 et IQR | Boxplot et détection de valeurs atypiques |
| Probabilités conditionnelles | Comparaison de groupes, fraude, précision et rappel |
| Corrélation | Exploration, choix des variables, limites de causalité |
