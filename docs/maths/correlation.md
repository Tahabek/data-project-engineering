# Corrélation et interprétation

## 1. Pearson et Spearman

Pearson mesure la liaison linéaire entre deux variables quantitatives, entre −1 et +1. Spearman repose sur les rangs et mesure une association monotone, pas nécessairement linéaire. Un coefficient proche de zéro n'exclut pas une relation non linéaire.

## 2. Exemple pratique

La température extérieure et les ventes de glaces peuvent augmenter ensemble. Une association ne prouve pas une causalité : saison, vacances et fréquentation peuvent expliquer les deux variables.

```python
import pandas as pd
df = pd.DataFrame({"temperature": [10, 15, 20, 25],
                   "ventes": [20, 30, 40, 50]})
# Exemple artificiel d'une liaison parfaitement linéaire
print(df.corr(method="pearson").round(2))
```

Dans cet exemple construit, r = 1. Sur des données réelles, commencer par un nuage de points, vérifier les extrêmes, les groupes et la taille de l'échantillon.

## 3. Fréquences, taux, incertitude

Comparer 4 erreurs sur 10 observations à 40 sur 100 donne le même taux (40 %), mais des niveaux d'incertitude différents. Un échantillon plus grand n'élimine pas un biais de sélection.

!!! tip "À retenir"
    Une corrélation est une piste d'investigation, pas une preuve de cause. Documenter les limites et vérifier les résultats par sous-population.

## Voir ce que la corrélation ne montre pas

<figure class="dpe-webfigure"><a href="https://commons.wikimedia.org/wiki/File:Julia-anscombe-plot-1.png"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/Julia-anscombe-plot-1.png" alt="Quartet d'Anscombe : distributions différentes malgré des statistiques similaires" loading="lazy" referrerpolicy="no-referrer"></a><figcaption>Quartet d'Anscombe : distributions différentes malgré des statistiques similaires — Cormullion, Wikimedia Commons, CC BY-SA 4.0. <a href="https://commons.wikimedia.org/wiki/File:Julia-anscombe-plot-1.png">Source et licence</a>. Figure non modifiée.</figcaption></figure>

Le calcul est une étape ; le graphique est un contrôle. Avant une régression, inspecter la forme de la relation, les points influents et les groupes.
