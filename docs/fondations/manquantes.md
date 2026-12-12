# Valeurs manquantes

<div class="dpe">
<article class="chapter" id="manquantes" style="--accent:#76baff"><header class="chapter-head"><div class="eyebrow">CYCLE DATA · 05.1</div><h2>Traiter les valeurs manquantes</h2><p>Comprendre l'absence avant de choisir une imputation.</p></header></article>

</div>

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

## 6. Faire varier la valeur extrême

Dans cet exemple indépendant, la dernière valeur connue est réglable. Comparez les imputations en modifiant la distribution.

<div class="dpe"><div class="lab" id="missing-lab"><div class="lab-top"><span>EXPÉRIENCE INTERACTIVE</span><strong>Comparer les méthodes d'imputation</strong></div><p>Modifiez la valeur extrême puis choisissez un traitement. Le tableau et le graphique se mettent à jour.</p><label>Valeur extrême : <output id="missing-value">48</output><input type="range" id="missing-slider" min="16" max="100" value="48"></label><label>Méthode <select id="missing-method"><option value="keep">Conserver NaN</option><option value="mean">Moyenne</option><option value="median">Médiane</option><option value="drop">Supprimer la ligne</option></select></label><div id="missing-metrics" class="metrics"></div><div id="missing-chart" class="dynamic-chart"></div><p id="missing-result" aria-live="polite"></p></div></div>


## Exemple(s) supplémentaire(s) avec sortie contrôlée

```python
# DPE_EXEC
import pandas as pd
df = pd.DataFrame({"age": [20, 22, None, 24, 80], "ville": ["Laval", None, "Laval", "Rennes", "Laval"]})
print("Âges manquants :", df["age"].isna().sum())
print(f"Taux d'absence : {100 * df['age'].isna().mean():.0f} %")
```

<div class="dpe"><div class="codebox"><div class="consolehead">SORTIE ATTENDUE · VÉRIFIÉE PAR CI</div><pre>Âges manquants : 1
Taux d'absence : 20 %</pre></div></div>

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

## 7. Pourquoi les données sont-elles absentes ?

| Mécanisme | Exemple | Conséquence |
|---|---|---|
| MCAR : absence indépendante des données | Panne aléatoire du dispositif | Une analyse sur cas complets peut rester non biaisée sous cette hypothèse, avec moins de précision |
| MAR : absence expliquée par des variables observées | Réponse moins fréquente dans une tranche d'âge connue | Envisager une méthode conditionnée par ces variables |
| MNAR : absence liée à une valeur non observée, même après conditionnement | Les personnes à revenus élevés déclarent moins leur revenu | Analyse de sensibilité et hypothèses explicites |
| Non applicable | Date de livraison d'une commande annulée | Conserver la distinction sémantique |

Le mécanisme ne peut généralement pas être établi avec certitude à partir du tableau incomplet seul.

## 8. Décider dans un cas réel

1. Mesurer les absences par colonne et par groupe.
2. Examiner le sens métier, les sentinelles et les jointures.
3. Étudier la distribution des valeurs connues ([rappels sur la moyenne et la médiane](../maths/centre.md)).
4. Choisir une règle : conserver, imputer, supprimer ou isoler.
5. Mesurer l'effet sur les KPI, la dispersion et les sous-populations.
6. Documenter les hypothèses, garder le brut et prévoir des tests.

??? question "Cas : revenu manquant pour 30 % des clients, surtout dans le segment premium. Remplacer par la médiane globale ?"
    Pas automatiquement : le taux par segment indique un risque de biais. Examiner la cause et les variables auxiliaires. Comparer plusieurs stratégies, documenter les hypothèses et vérifier les résultats par segment.
