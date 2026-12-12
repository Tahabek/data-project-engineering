# Valeurs aberrantes et données invalides

<div class="dpe">
<article class="chapter" id="aberrantes" style="--accent:#76baff"><header class="chapter-head"><div class="eyebrow">CYCLE DATA · 05.3</div><h2>Détecter les valeurs aberrantes</h2><p>Distinguer une valeur rare d'une mesure impossible.</p></header></article>

</div>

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

## 5. Manipuler le boxplot

Les quartiles et les moustaches évoluent lorsque la dernière observation change. Les seuils sont tracés en pointillés ; les points au-delà restent des candidats à examiner.

<div class="dpe"><div class="lab" id="outlier-lab"><div class="lab-top"><span>EXPÉRIENCE INTERACTIVE</span><strong>Manipuler un boxplot</strong></div><p>Déplacez la dernière valeur et ajustez le multiplicateur IQR pour voir quelles observations sont signalées.</p><label>Dernière valeur : <output id="outlier-value">50</output><input type="range" id="outlier-slider" min="22" max="80" value="50"></label><label>Multiplicateur : <output id="outlier-k-value">1.5</output><input type="range" id="outlier-k" min="0.5" max="3" step="0.5" value="1.5"></label><div class="metrics" id="outlier-metrics"></div><div class="dynamic-chart" id="outlier-chart"></div><p id="outlier-result" aria-live="polite"></p></div></div>


## Exemple(s) supplémentaire(s) avec sortie contrôlée

```python
# DPE_EXEC
import pandas as pd
s = pd.Series([10, 12, 14, 16, 18, 20, 22, 50])
q1, q3 = s.quantile([0.25, 0.75])
iqr = q3 - q1
bas, haut = q1 - 1.5 * iqr, q3 + 1.5 * iqr
suspectes = s[(s < bas) | (s > haut)]
print(f"Q1={q1}, Q3={q3}, IQR={iqr}")
print(f"Bornes : {bas}, {haut}")
print("Valeurs à vérifier :", suspectes.tolist())
```

<div class="dpe"><div class="codebox"><div class="consolehead">SORTIE ATTENDUE · VÉRIFIÉE PAR CI</div><pre>Q1=13.5, Q3=20.5, IQR=7.0
Bornes : 3.0, 31.0
Valeurs à vérifier : [50]</pre></div></div>

## 6. Distinguer détection et décision

| Situation | Diagnostic | Action |
|---|---|---|
| Âge = −5 | Impossible selon la règle métier | Isoler, vérifier la source |
| Achat = 10 000 € | Rare mais plausible | Conserver si justifié |
| Durée = 0 min | Ambiguë | Vérifier le sens et l'unité |
| Température = 95 | Peut être en Fahrenheit | Contrôler l'unité avant correction |
| Pic de ventes en décembre | Saisonnalité possible | Comparer avec des périodes comparables |

Ne pas appliquer une règle IQR globale à des groupes naturellement différents (par exemple des produits à prix très différents). Ne pas confondre une anomalie univariée avec une combinaison inhabituelle de valeurs.

??? question "Une observation à 50 est signalée par IQR ; elle correspond à une commande vérifiée. Faut-il la supprimer ?"
    Non. Elle appartient à la réalité métier. On peut produire en complément une analyse robuste ou une analyse de sensibilité, avec et sans cette observation, en précisant l'objectif.
