# Traiter les valeurs manquantes

<div class="dpe">
<article class="chapter" id="manquantes" style="--accent:#76baff"><header class="chapter-head"><div class="eyebrow">CYCLE DATA · 05.1</div><h2>Traiter les valeurs manquantes</h2><p>Comprendre l'absence avant de choisir une imputation.</p></header></article>

</div>

## 1. Qu'est-ce qu'une valeur manquante ?

Une valeur manquante est une information inconnue, non collectée ou non applicable. Elle peut apparaître comme NaN, NULL, None, cellule vide ou code conventionnel (par exemple -999 si la documentation le précise). **Zéro n'est pas une valeur manquante par défaut.**

| Cause possible | Exemple | Réponse |
|---|---|---|
| Oubli aléatoire | un champ non saisi | étudier le taux d'absence |
| Absence liée à un autre champ | revenu absent pour une catégorie | analyser par groupe |
| Absence liée à la valeur elle-même | revenus élevés non déclarés | risque de biais ; documenter les limites |
| Non applicable | date de livraison d'une commande annulée | conserver un statut adapté |

## 2. Visualiser et détecter les absences

La bibliothèque [missingno](https://github.com/ResidentMario/missingno#matrix) montre une matrice de complétude sur un échantillon de collisions de New York : les zones vides signalent les données absentes. Voir les figures originales et leurs commentaires dans la documentation. Pour vos propres données, `missingno.matrix(df)` permet de rechercher des motifs d'absence.




```python
# DPE_EXEC
import pandas as pd
df = pd.DataFrame({"age": [20, 22, None, 24, 80], "ville": ["Laval", None, "Laval", "Rennes", "Laval"]})
print("Âges manquants :", df["age"].isna().sum())
print(f"Taux d'absence : {100 * df['age'].isna().mean():.0f} %")
```

<div class="dpe"><div class="codebox"><div class="consolehead">SORTIE ATTENDUE · VÉRIFIÉE PAR CI</div><pre>Âges manquants : 1
Taux d'absence : 20 %</pre></div></div>


## 3. Moyenne, médiane, mode : quelle différence ?

Prenons une série fictive : **10, 12, 14, 16, 48, ?**. La somme des cinq valeurs connues vaut 100. La moyenne est 100/5 = 20 ; la médiane est la valeur centrale de la série triée, 14. La valeur 48 augmente la moyenne sans déplacer la médiane.

<div class="dpe"><div class="lab" id="missing-lab"><div class="lab-top"><span>EXPÉRIENCE INTERACTIVE</span><strong>Comparer les méthodes d'imputation</strong></div><p>Modifiez la valeur extrême puis choisissez un traitement. Le tableau et le graphique se mettent à jour.</p><label>Valeur extrême : <output id="missing-value">48</output><input type="range" id="missing-slider" min="16" max="100" value="48"></label><label>Méthode <select id="missing-method"><option value="keep">Conserver NaN</option><option value="mean">Moyenne</option><option value="median">Médiane</option><option value="drop">Supprimer la ligne</option></select></label><div id="missing-metrics" class="metrics"></div><div id="missing-chart" class="dynamic-chart"></div><p id="missing-result" aria-live="polite"></p></div></div>

| Méthode | Quand la considérer | Limite |
|---|---|---|
| Moyenne | distribution assez symétrique sans extrêmes dominants | sensible aux valeurs extrêmes |
| Médiane | distribution asymétrique ou extrêmes | réduit artificiellement la variabilité |
| Mode | variable catégorielle | renforce la catégorie dominante |
| Suppression | peu de lignes absentes et biais acceptable | perte d'information |
| Indicateur d'absence | l'absence peut avoir un sens | ne résout pas la cause |
| Interpolation | série ordonnée et hypothèse justifiée | peut utiliser le futur si mal appliquée |

## 4. Le code : comparaison sur les mêmes données


```python
# DPE_EXEC
import pandas as pd
s = pd.Series([10, 12, 14, 16, 48, None])
# Calculer les statistiques sans les valeurs manquantes.
print("Moyenne :", s.mean())
print("Médiane :", s.median())
# Comparer les imputations sans modifier la série brute.
print("Avec moyenne :", s.fillna(s.mean()).tolist())
print("Avec médiane :", s.fillna(s.median()).tolist())
# Pour une catégorie, prendre le mode si cela est justifié.
ville = pd.Series(["Laval", "Rennes", None, "Laval"])
print("Mode :", ville.mode().iloc[0])
```

<div class="dpe"><div class="codebox"><div class="consolehead">SORTIE ATTENDUE · VÉRIFIÉE PAR CI</div><pre>Moyenne : 20.0
Médiane : 14.0
Avec moyenne : [10.0, 12.0, 14.0, 16.0, 48.0, 20.0]
Avec médiane : [10.0, 12.0, 14.0, 16.0, 48.0, 14.0]
Mode : Laval</pre></div></div>


## 5. Éviter la fuite de données en Machine Learning

Calculez les valeurs de remplacement sur l'entraînement seulement ; utilisez les mêmes statistiques pour la validation, le test et la production. Une imputation utilisant les données de test fausse l'évaluation.

!!! warning "Attention"
    Ne remplacez pas une cible inconnue par sa moyenne pour créer de faux labels. Comparer les effets sur les distributions et les résultats métier.

