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

## 5. Lire un arbre pondéré étape par étape

<figure class="dpe-webfigure">
<svg viewBox="0 0 680 340" role="img" aria-label="Arbre de production A 60 pour cent et B 40 pour cent, défauts conditionnels 2 et 5 pour cent" style="width:100%;max-width:680px">
<rect width="680" height="340" rx="12" fill="#15263a"/>
<g stroke="#83b9fd" stroke-width="2" fill="none"><path d="M88 170L280 85M88 170L280 255M320 85L500 40M320 85L500 130M320 255L500 210M320 255L500 300"/></g>
<g fill="#e1eaf5" font-size="13"><text x="12" y="165">Pièce</text><text x="160" y="112">0,60</text><text x="160" y="242">0,40</text><text x="290" y="90" font-weight="bold">A</text><text x="290" y="260" font-weight="bold">B</text><text x="405" y="48">0,02</text><text x="405" y="120">0,98</text><text x="405" y="218">0,05</text><text x="405" y="297">0,95</text><text x="510" y="45" fill="#ffbf70">D : 1,2 %</text><text x="510" y="135">Non D : 58,8 %</text><text x="510" y="215" fill="#ffbf70">D : 2 %</text><text x="510" y="305">Non D : 38 %</text></g>
<g fill="#6ee7d2"><circle cx="88" cy="170" r="5"/><circle cx="280" cy="85" r="5"/><circle cx="280" cy="255" r="5"/></g>
</svg>
<figcaption>Arbre original du cas de production : multiplier les branches d'un chemin, additionner les chemins menant au défaut. Les probabilités des feuilles totalisent 100 %.</figcaption>
</figure>

### 5.1 Passer de l'arbre au tableau

| Ligne | Défectueuses | Conformes | Total |
|---|---:|---:|---:|
| A | 120 | 5880 | 6000 |
| B | 200 | 3800 | 4000 |
| Total | 320 | 9680 | 10000 |

- P(D | B) = 200/4000 = 5 % : parmi les pièces de B.
- P(B | D) = 200/320 = 62,5 % : parmi les pièces défectueuses.
- P(B ∩ D) = 200/10000 = 2 % : parmi toutes les pièces.

Le dénominateur change avec la question.

### 5.2 Formules générales

\[
P(D)=P(A)P(D\mid A)+P(B)P(D\mid B)
\]

\[
P(B\mid D)=\frac{P(D\mid B)P(B)}{P(D)}
\]

La première formule suppose que A et B forment une partition (événements disjoints et exhaustifs). La seconde suppose P(D)>0.

## 6. Exercice corrigé : détection de fraude

Une transaction sur 100 est frauduleuse. Un système signale 90 % des fraudes et 5 % des transactions légitimes.

??? question "Si une transaction est signalée, quelle est la probabilité qu'elle soit réellement frauduleuse ?"
    Sur 10 000 transactions : 100 fraudes, dont 90 signalées ; 9 900 transactions légitimes, dont 495 signalées. Total alertes = 585. P(fraude | alerte) = 90/585 ≈ 15,38 %. Même avec une sensibilité élevée, la précision peut être faible quand l'événement est rare.
