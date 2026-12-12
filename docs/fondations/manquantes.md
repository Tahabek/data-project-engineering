# Valeurs manquantes

## 1. Identifier avant de corriger

Une valeur manquante signifie « inconnue » ou « non applicable », pas zéro. Une température non relevée n'est pas une température de 0°C. Identifier la cause : panne de capteur, refus de réponse, absence structurelle, erreur de jointure.

```python
import pandas as pd
df = pd.DataFrame({"duree": [10, 12, 14, 16, 100, None],
                   "ville": ["Laval", "Rennes", "Laval", "Laval", None, "Rennes"]})
# Nombre puis pourcentage de valeurs absentes par colonne
print(df.isna().sum())
print((df.isna().mean()*100).round(1))
```

Durée : 1/6 soit 16,7 % ; ville : 1/6 soit 16,7 %. Vérifier aussi les codes sentinelles (chaîne vide, « N/A », -999) selon la documentation, jamais à l'aveugle.

## 2. Comparer les stratégies

<div class="dpe"><div class="lab"><div class="lab-top"><span>LAB · IMPUTATION</span><strong>Observer l'effet du choix</strong></div><p>Données fictives : 10, 12, 14, 16, 100 et une valeur inconnue.</p><label for="impute-method">Stratégie</label> <select id="impute-method"><option value="keep">Conserver inconnue</option><option value="mean">Moyenne</option><option value="median">Médiane</option><option value="drop">Supprimer la ligne</option><option value="zero">Zéro (comparaison)</option></select><div id="impute-metrics" class="metrics"></div><div id="impute-chart" class="dynamic-chart"></div><p id="impute-comment" aria-live="polite"></p></div></div>

| Méthode | Cas adapté | Limite |
|---|---|---|
| Moyenne | Distribution assez symétrique sans extrêmes dominants | Sensible aux extrêmes, réduit la variance |
| Médiane | Distribution asymétrique ou extrêmes | Réduit aussi la variance ; ignore les relations |
| Mode | Catégorie fréquente, si hypothèse justifiée | Renforce la catégorie dominante |
| Catégorie « Inconnu » | Valeur absente informative | Ne doit pas devenir une fausse catégorie métier |
| Suppression | Peu de lignes, absence non sélective, analyse compatible | Perte de données et biais possible |
| Interpolation | Série temporelle, continuité plausible | Ne convient pas à tous les signaux ; éviter l'usage de données futures en prévision |
| Imputation par groupe / KNN | Groupes comparables, variables auxiliaires utiles | Plus complexe, risque de fuite et de biais |

## 3. Application avec pandas

```python
import pandas as pd
s = pd.Series([10, 12, 14, 16, 100, None])
# Conserver un indicateur d'absence et ne pas écraser le brut
imputed = pd.DataFrame({"original": s, "absent": s.isna(),
                       "moyenne": s.fillna(s.mean()),
                       "mediane": s.fillna(s.median())})
print(imputed.tail(1))
```

Pour la dernière ligne, moyenne = 30,4 et médiane = 14. Elles ne révèlent pas la vraie valeur inconnue : ce sont des estimations.

## 4. En Machine Learning : éviter la fuite de données

```python
from sklearn.impute import SimpleImputer
# L'imputation est ajustée uniquement sur le train
train = [[10], [12], [14], [None]]
test = [[100], [None]]
imputer = SimpleImputer(strategy="median")
X_train = imputer.fit_transform(train)
X_test = imputer.transform(test)
print(X_test.ravel())
```

Résultat attendu : [100., 12.]. Le 100 du test ne participe pas à la médiane apprise.

[Documentation scikit-learn : comparaison d'imputations sur des datasets réels](https://scikit-learn.org/stable/auto_examples/impute/plot_missing_values.html).

!!! warning "À ne pas faire"
    Remplacer toutes les absences par zéro ou calculer une imputation sur le dataset entier avant un split ML.

## 5. Livrable

Rapport par colonne : taux d'absence, cause plausible, traitement, nombre de lignes impactées, hypothèses et limites.
