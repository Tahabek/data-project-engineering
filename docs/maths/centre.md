# Moyenne, médiane et mode

## 1. Moyenne arithmétique

La moyenne répartit uniformément la somme des valeurs entre les observations : \(\bar{x}=\frac{1}{n}\sum_{i=1}^{n} x_i\).

Exemple : les durées 10, 12, 14, 16, 18 minutes donnent une somme de 70 et une moyenne de 14 minutes. Elle est utile lorsque les valeurs sont assez symétriques et comparables, ou lorsque le total par observation est important.

## 2. Médiane

Trier les valeurs. Pour un effectif impair, prendre la valeur centrale ; pour un effectif pair, prendre la moyenne des deux centrales.

- 10, 12, 14, 16, 18 → médiane 14.
- 10, 12, 14, 16 → médiane 13.

La médiane résiste mieux aux valeurs extrêmes. Elle indique le centre de la distribution, sans représenter le total.

## 3. Comparaison interactive

<div class="dpe"><div class="lab"><div class="lab-top"><span>LAB · STATISTIQUES</span><strong>Une valeur extrême change-t-elle tout ?</strong></div><p>Les quatre premières durées restent fixes. Modifiez la dernière observation.</p><label for="centre-slider">Dernière durée : <output id="centre-value">18</output> min</label><input id="centre-slider" type="range" min="18" max="200" value="18" step="1" style="width:100%"><div id="centre-metrics" class="metrics"></div><div id="centre-chart" class="dynamic-chart"></div><p id="centre-comment" aria-live="polite"></p></div></div>

Avec 10, 12, 14, 16, 100, la moyenne monte à 30,4, mais la médiane reste à 14. La valeur 100 peut être réelle : elle ne doit pas être supprimée automatiquement.

## 4. Quand choisir quoi ?

| Besoin | Indicateur | Pourquoi |
|---|---|---|
| Coût moyen par dossier | Moyenne | La somme des coûts compte |
| Salaire typique | Médiane | Les très hauts salaires tirent la moyenne |
| Durée très asymétrique | Médiane + quartiles | Rend visibles centre et dispersion |
| Catégorie la plus fréquente | Mode | Applicable aux catégories |
| Comparer des moyennes de groupes | Moyenne pondérée | Tenir compte des effectifs |

Pour 10 mesures de moyenne 20 et 90 de moyenne 40 : moyenne globale = (10 × 20 + 90 × 40) / 100 = 38, et non 30.

## 5. Python

```python
from statistics import mean, median, multimode

# Mesures indépendantes, exemple fictif
x = [10, 12, 14, 16, 100]
print(mean(x), median(x))
print(multimode(["A", "B", "A", "C"]))
```

Résultat attendu : 30.4, 14, puis ['A'].

!!! question "À vérifier dans votre projet"
    La moyenne et la médiane sont-elles très différentes ? Si oui, visualisez la distribution avant de choisir.
