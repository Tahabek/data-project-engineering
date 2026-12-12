# Détecter les valeurs aberrantes

<div class="dpe">
<article class="chapter" id="aberrantes" style="--accent:#76baff"><header class="chapter-head"><div class="eyebrow">CYCLE DATA · 05.3</div><h2>Détecter les valeurs aberrantes</h2><p>Distinguer une valeur rare d'une mesure impossible.</p></header></article>

</div>

## 1. Trois situations différentes

Une valeur atypique est éloignée du reste de la distribution. Elle peut être vraie (une commande exceptionnelle), erronée (capteur défaillant) ou simplement incompatible avec une règle métier (âge négatif).

| Type | Exemple | Action |
|---|---|---|
| Impossible selon une règle | durée négative | isoler puis corriger si preuve |
| Extrême mais plausible | dépense exceptionnelle | conserver ou analyser séparément |
| Erreur de mesure | 180 cm saisis comme 180 m | corriger si unité confirmée |

## 2. Méthode IQR (intervalle interquartile)

Q1 est le quantile à 25 %, Q3 celui à 75 %. L'IQR = Q3 − Q1 représente la dispersion des 50 % centraux. On repère conventionnellement les valeurs inférieures à Q1 − 1,5 × IQR ou supérieures à Q3 + 1,5 × IQR. Ces bornes signalent des candidats à examiner, pas des erreurs certaines.

Pour **10, 12, 14, 16, 18, 20, 22, 50**, avec interpolation linéaire : Q1 = 13,5 ; Q3 = 20,5 ; IQR = 7 ; bornes = 3 et 31. La valeur 50 est signalée.

<div class="dpe"><div class="lab" id="outlier-lab"><div class="lab-top"><span>EXPÉRIENCE INTERACTIVE</span><strong>Manipuler un boxplot</strong></div><p>Déplacez la dernière valeur et ajustez le multiplicateur IQR pour voir quelles observations sont signalées.</p><label>Dernière valeur : <output id="outlier-value">50</output><input type="range" id="outlier-slider" min="22" max="80" value="50"></label><label>Multiplicateur : <output id="outlier-k-value">1.5</output><input type="range" id="outlier-k" min="0.5" max="3" step="0.5" value="1.5"></label><div class="metrics" id="outlier-metrics"></div><div class="dynamic-chart" id="outlier-chart"></div><p id="outlier-result" aria-live="polite"></p></div></div>

<div class="dpe"><figure class="web-figure"><a href="https://commons.wikimedia.org/wiki/File:Beispielboxplot.png" target="_blank" rel="noopener noreferrer"><img src="https://upload.wikimedia.org/wikipedia/commons/2/25/Beispielboxplot.png" alt="Boxplot de référence : deux observations sous la moustache inférieure" loading="lazy" referrerpolicy="no-referrer"></a><figcaption>Boxplot de référence : deux observations sous la moustache inférieure · Schlurcher, CC BY 4.0 · <a href="https://creativecommons.org/licenses/by/4.0/">Licence</a> · <a href="https://commons.wikimedia.org/wiki/File:Beispielboxplot.png">Source originale</a> (image non modifiée).</figcaption></figure></div>

## 3. Détection en Python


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


## 4. Choisir le traitement

- **Conserver** si la valeur est valide et importante.
- **Corriger** si la source permet d'établir la valeur correcte.
- **Isoler** si elle est invalide mais non corrigeable.
- **Transformer** (logarithme pour des mesures strictement positives, par exemple) si le modèle le justifie.
- **Écrêter** seulement si la justification et l'effet sont documentés.

Le z-score, distance à la moyenne en écarts-types, est une autre heuristique. Il est sensible aux extrêmes et peu adapté aux distributions fortement asymétriques. Pour une série temporelle, tenir compte de la saisonnalité.

!!! warning "À retenir"
    N'utilisez pas IQR comme une règle de suppression universelle. En ML, les seuils appris sont calculés sur l'entraînement.

