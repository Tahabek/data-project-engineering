# Probabilités conditionnelles et arbre pondéré

## 1. Les événements

Un événement est un résultat ou un ensemble de résultats. P(A) varie de 0 à 1. P(non A) = 1 − P(A).

La probabilité conditionnelle mesure la fréquence d'un événement dans une population déjà sélectionnée : \(P(B\mid A)=\frac{P(A\cap B)}{P(A)}\), si P(A)>0.

## 2. Exemple métier : contrôle qualité

Une entreprise fictive utilise deux lignes de production. A produit 60 % des pièces, B 40 %. Parmi les pièces A, 2 % sont défectueuses ; parmi B, 5 %.

<figure class="dpe-webfigure"><a href="https://commons.wikimedia.org/wiki/File:Probability_tree_diagram.svg"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/Probability_tree_diagram.svg" alt="Arbre pondéré générique : probabilités conditionnelles le long des branches" loading="lazy" referrerpolicy="no-referrer"></a><figcaption>Arbre pondéré générique : probabilités conditionnelles le long des branches — Gnathan87, Wikimedia Commons, CC0 1.0. <a href="https://commons.wikimedia.org/wiki/File:Probability_tree_diagram.svg">Source et licence</a>. Figure originale non modifiée.</figcaption></figure>

Dans notre exemple, les branches sont :

<div class="dpe-tree" role="img" aria-label="A 60 pour cent, défaut 2 pour cent ; B 40 pour cent, défaut 5 pour cent"><div><strong>Production</strong></div><div><strong>A · 60 %</strong><span>Défaut 2 % → 1,2 %</span><span>Conforme 98 % → 58,8 %</span></div><div><strong>B · 40 %</strong><span>Défaut 5 % → 2 %</span><span>Conforme 95 % → 38 %</span></div></div>

## 3. Règles à retenir

**Multiplier le long d'un chemin** : P(A ∩ D) = 0,60 × 0,02 = 0,012.

**Additionner les chemins menant au même événement** (probabilités totales) : P(D) = 0,012 + 0,020 = 0,032 = 3,2 %.

**Inverser le conditionnement avec Bayes** : P(B | D) = 0,020 / 0,032 = 62,5 %. Attention : P(D | B) = 5 %, ce n'est pas P(B | D).

Sur 10 000 pièces : A produit 6 000 pièces dont 120 défauts ; B 4 000 dont 200 défauts. Sur 320 défauts, 200 proviennent de B.

<div class="dpe"><div class="lab"><div class="lab-top"><span>LAB · BAYES</span><strong>Changer le taux de défaut de B</strong></div><label for="bayes-slider">Taux B : <output id="bayes-value">5</output> %</label><input id="bayes-slider" type="range" min="0" max="20" value="5" step=".5" style="width:100%"><div id="bayes-metrics" class="metrics"></div><p id="bayes-comment" aria-live="polite"></p></div></div>

## 4. Application Data

En analyse client, comparer le taux de conversion par canal plutôt que les seuls nombres de conversions. En classification, la précision est P(classe positive réelle | prédiction positive) et le rappel P(prédiction positive | classe positive réelle).

L'indépendance signifie P(B | A) = P(B) si P(A)>0 ; ne jamais la supposer sans justification.
