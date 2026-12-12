# Valeurs aberrantes et données invalides

## 1. Rare ne signifie pas faux

Une commande de 10 000 € peut être exceptionnelle mais réelle. Un âge négatif est incompatible avec la définition de l'âge. Une température de 100 peut être correcte en Fahrenheit mais pas dans certains contextes en Celsius.

Distinguer erreur certaine, anomalie statistique et événement métier rare.

## 2. Règle IQR

Reprendre les [rappels sur Q1, Q3 et IQR](../maths/dispersion.md). Série : 5, 8, 10, 12, 14, 16, 18, 20, 50. Q1=10, Q3=18, IQR=8. Les seuils de Tukey sont -2 et 30.

![Boxplot original de Wikimedia Commons](https://commons.wikimedia.org/wiki/Special:FilePath/Example_Boxplot.svg)

*StefanPohl, [figure originale CC0](https://commons.wikimedia.org/wiki/File:Example_Boxplot.svg). Exemple indépendant de notre série.*

```python
import pandas as pd
s = pd.Series([5,8,10,12,14,16,18,20,50])
q1, q3 = s.quantile([.25,.75])
iqr = q3-q1
flags = (s < q1-1.5*iqr) | (s > q3+1.5*iqr)
print(s[flags].tolist())
```

Résultat attendu : [50]. Le modèle statistique signale une valeur, il ne prouve pas une erreur.

## 3. Quelle méthode ?

| Méthode | Utilité | Limites |
|---|---|---|
| Bornes métier | Âge, quantité, unités | Nécessite une définition fiable |
| IQR | Distribution asymétrique ou univariée | Dépend des quartiles, peut signaler des valeurs légitimes |
| Z-score | Échelle et dispersion assez stables | Moyenne et écart-type sensibles aux extrêmes |
| Analyse par groupe | Comparer des observations homogènes | Petits groupes instables |
| Isolation Forest | Plusieurs variables et anomalies complexes | Modèle à valider, pas une preuve d'erreur |

## 4. Après détection

Conserver la valeur si réelle ; corriger uniquement depuis une source vérifiée ; isoler si incertaine ; exclure avec raison documentée si invalide. Un plafonnement (winsorisation) peut être testé pour une analyse robuste mais change les données et doit être explicite. Pour le ML, apprendre les seuils sur le train.

!!! question "Diagnostic"
    Quel effet a la décision sur vos KPI ? Comparez résultats avant/après, effectif et distribution.
