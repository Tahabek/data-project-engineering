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
