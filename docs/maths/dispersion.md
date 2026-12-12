# Variance, écart-type, quartiles et IQR

## 1. Pourquoi le centre ne suffit pas

Les séries [9, 10, 11] et [0, 10, 20] ont la même moyenne (10), mais des dispersions différentes. La première est beaucoup plus stable.

La variance descriptive d'une population est \(\sigma^2=\frac{1}{n}\sum_i(x_i-\bar{x})^2\). L'écart-type \(\sigma=\sqrt{\sigma^2}\) s'exprime dans l'unité d'origine. Pour estimer la variance d'une population à partir d'un échantillon, on utilise souvent n−1 au dénominateur.

## 2. Distribution normale

<figure class="dpe-webfigure"><a href="https://commons.wikimedia.org/wiki/File:Standard_Normal_Distribution_en_svg.svg"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/Standard_Normal_Distribution_en_svg.svg" alt="Courbe normale centrée : les zones indiquent la proportion théorique autour de la moyenne" loading="lazy" referrerpolicy="no-referrer"></a><figcaption>Courbe normale centrée : les zones indiquent la proportion théorique autour de la moyenne — D Wells ; adaptation anglaise SpareHeadOne, Wikimedia Commons, CC BY 4.0. <a href="https://commons.wikimedia.org/wiki/File:Standard_Normal_Distribution_en_svg.svg">Source et licence</a>. Figure originale non modifiée.</figcaption></figure>

La règle 68–95–99,7 % concerne une distribution normale, pas toutes les distributions. Une distribution asymétrique ou multimodale demande une autre lecture.

## 3. Quartiles

Q1 = 25e percentile, Q2 = médiane, Q3 = 75e percentile. L'écart interquartile mesure l'étendue de la moitié centrale : \(IQR=Q_3-Q_1\).

Exemple trié : 5, 8, 10, 12, 14, 16, 18, 20, 50. Avec la convention d'interpolation linéaire de pandas : Q1 = 10, Q2 = 14, Q3 = 18, IQR = 8. D'autres conventions donnent parfois des résultats différents ; préciser celle utilisée.

<figure class="dpe-webfigure"><a href="https://commons.wikimedia.org/wiki/File:Example_Boxplot.svg"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/Example_Boxplot.svg" alt="Exemple de boîte à moustaches : centre, dispersion et étendue" loading="lazy" referrerpolicy="no-referrer"></a><figcaption>Exemple de boîte à moustaches : centre, dispersion et étendue — StefanPohl, Wikimedia Commons, CC0 1.0. <a href="https://commons.wikimedia.org/wiki/File:Example_Boxplot.svg">Source et licence</a>. Figure originale non modifiée.</figcaption></figure>

## 4. Détection des valeurs atypiques avec IQR

Bornes de Tukey : \(Q_1-1.5\times IQR\) et \(Q_3+1.5\times IQR\). Pour l'exemple : -2 et 30. Le 50 est un candidat à investiguer, pas nécessairement une erreur.

<div class="dpe"><div class="lab"><div class="lab-top"><span>LAB · IQR</span><strong>Modifiez le coefficient de détection</strong></div><label for="iqr-slider">Coefficient : <output id="iqr-k">1.5</output></label><input id="iqr-slider" type="range" min=".5" max="4" step=".1" value="1.5" style="width:100%"><div id="iqr-metrics" class="metrics"></div><div id="iqr-chart" class="dynamic-chart"></div><p id="iqr-comment" aria-live="polite"></p></div></div>

## 5. Python et choix de méthode

```python
import pandas as pd
x = pd.Series([5, 8, 10, 12, 14, 16, 18, 20, 50])
# Quantiles interpolés par défaut
q1, q3 = x.quantile([.25, .75])
iqr = q3 - q1
lo, hi = q1 - 1.5*iqr, q3 + 1.5*iqr
print(q1, q3, iqr, lo, hi)
print(x[(x < lo) | (x > hi)].tolist())
```

Résultat attendu : 10.0, 18.0, 8.0, -2.0, 30.0 ; [50].

Un z-score mesure la distance à la moyenne en écarts-types : \(z=(x-\bar{x})/s\). Le seuil |z| > 3 est une heuristique, sensible aux extrêmes. Préférer IQR ou des règles métier pour des distributions asymétriques ; comparer par groupe si les populations sont différentes.

## 6. Décomposer la variance à la main

Prenons trois mesures : 8, 10, 12. La moyenne vaut 10.

| Valeur | Écart à la moyenne | Écart au carré |
|---:|---:|---:|
| 8 | -2 | 4 |
| 10 | 0 | 0 |
| 12 | 2 | 4 |

La variance descriptive vaut 8/3, soit environ 2,67 ; l'écart-type vaut environ 1,63. Avec la convention d'échantillon corrigée, la variance vaut 8/(3−1)=4 et l'écart-type vaut 2. Les deux résultats correspondent à des objectifs différents.

### 6.1 Comment lire un boxplot ?

Un boxplot de Tukey montre la médiane, les quartiles, puis les moustaches qui vont jusqu'aux observations extrêmes encore comprises dans les bornes. Les bornes théoriques ne sont donc pas nécessairement les extrémités des moustaches.

<figure class="dpe-webfigure">
<svg viewBox="0 0 660 220" role="img" aria-label="Boxplot de la série 5 8 10 12 14 16 18 20 50, Q1 10, médiane 14, Q3 18, moustaches 5 et 20, valeur atypique 50" style="width:100%;max-width:660px">
<rect width="660" height="220" rx="12" fill="#15263a"/>
<g stroke="#b3c6dc" fill="none" stroke-width="2"><path d="M100 90H150M230 90H250M100 75V105M250 75V105"/><path d="M50 165H600" opacity=".6"/></g>
<rect x="150" y="65" width="80" height="50" fill="#274f72" stroke="#83b9fd" stroke-width="2"/><path d="M190 65V115" stroke="#6ee7d2" stroke-width="3"/><circle cx="550" cy="90" r="6" fill="#ffbf70"/>
<path d="M350 48V165" stroke="#ffbf70" stroke-dasharray="5 5" opacity=".8"/>
<g fill="#e1eaf5" font-size="12" text-anchor="middle"><text x="100" y="129">5</text><text x="150" y="145">Q1=10</text><text x="190" y="51">Q2=14</text><text x="230" y="129">Q3=18</text><text x="270" y="105">20</text><text x="350" y="38">Borne 30</text><text x="550" y="72">50</text><text x="50" y="185">0</text><text x="600" y="185">55</text></g>
</svg>
<figcaption>Figure originale calculée sur la série du cours : IQR = 8 ; la moustache supérieure s'arrête à 20, dernière observation non signalée ; 50 reste à investiguer.</figcaption>
</figure>

### 6.2 Choisir l'indicateur de dispersion

| Question | Indicateur | Justification |
|---|---|---|
| Quelle est l'amplitude totale ? | Maximum − minimum | Simple, mais sensible aux extrêmes |
| Quelle est la dispersion centrale ? | IQR | Robuste face aux extrêmes |
| À quelle distance du centre se trouvent les mesures ? | Écart-type | Même unité que les données |
| Deux mesures ont-elles des échelles différentes ? | Standardisation | Comparaison en unités d'écart-type ; vérifier l'objectif |

## 7. S'entraîner

??? question "Exercice — 2, 4, 6, 8, 10, 12, 14, 16, 40 : repérer les valeurs atypiques."
    Avec l'interpolation linéaire : Q1 = 6, Q2 = 10, Q3 = 14. IQR = 8. Bornes : −6 et 26. Seul 40 est signalé. Il faut vérifier son origine avant de décider de le traiter.
