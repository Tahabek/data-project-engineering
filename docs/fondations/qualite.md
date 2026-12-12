# Nettoyer et contrôler les données

<div class="dpe">
<article class="chapter" id="qualite" style="--accent:#76baff"><header class="chapter-head"><div class="eyebrow">CYCLE DATA · 05</div><h2>Nettoyer et contrôler les données</h2><p>Une anomalie n'est pas toujours une erreur. Inspecter, justifier, traiter, vérifier.</p></header></article>

</div>

## 1. Les quatre familles de problèmes

<div class="dpe"><div class="quality-grid"><a href="../manquantes/"><b>01 · Valeurs manquantes</b><span>NaN, absence, moyenne, médiane, mode</span></a><a href="../doublons/"><b>02 · Doublons</b><span>Identifiants, grain, conflits</span></a><a href="../aberrantes/"><b>03 · Valeurs aberrantes</b><span>IQR, boxplot, règles métier</span></a><a href="../formats/"><b>04 · Formats incohérents</b><span>Types, unités, dates, catégories</span></a></div></div>

Ne nettoyez jamais à l'aveugle. Une valeur négative peut être une erreur pour une distance, mais valide pour un remboursement ou une température. Une absence peut être informative.

## 2. Laboratoire de diagnostic global

<div class="dpe"><div class="lab" id="quality-lab"><div class="lab-top"><span>LAB 01 · NETTOYAGE</span><strong>Inspecter les anomalies</strong></div><p>Activez les traitements pour observer leur effet. Données fictives ; la valeur manquante reste inconnue.</p><div class="lab-controls"><label><input type="checkbox" id="qdup"> Supprimer le doublon exact</label><label><input type="checkbox" id="qinvalid"> Isoler la valeur négative</label><label><input type="checkbox" id="qnorm"> Uniformiser les villes</label></div><div class="metrics" id="qmetrics"></div><div class="table-scroll"><table><thead><tr><th>ID</th><th>Ville</th><th>Montant (€)</th><th>Contrôle</th></tr></thead><tbody id="qrows"></tbody></table></div><p id="qmessage" aria-live="polite"></p></div></div>

Le laboratoire illustre trois opérations indépendantes : dédupliquer les lignes exactes, isoler les valeurs négatives dans un contexte où elles sont invalides, normaliser les catégories. La valeur manquante reste inconnue.

## 3. Construire un rapport qualité


```python
# DPE_EXEC
import pandas as pd

# Une ligne correspond à une mesure fictive.
df = pd.DataFrame({"id": [1, 2, 2, 3], "mesure": [10, 15, 15, None]})
print("Avant :", len(df))
print("Doublons exacts :", df.duplicated().sum())
print("Manquantes :", df["mesure"].isna().sum())
# On conserve une seule copie des lignes identiques.
nettoye = df.drop_duplicates()
print("Après :", len(nettoye))
print("Manquantes après :", nettoye["mesure"].isna().sum())
```

<div class="dpe"><div class="codebox"><div class="consolehead">SORTIE ATTENDUE · VÉRIFIÉE PAR CI</div><pre>Avant : 4
Doublons exacts : 1
Manquantes : 1
Après : 3
Manquantes après : 1</pre></div></div>


## 4. Appliquer une démarche reproductible

<div class="dpe"><div class="flow-compare"><div><span>Inspecter</span><i>→</i><span>Définir les règles</span><i>→</i><span>Traiter</span><i>→</i><span>Recontrôler</span></div></div></div>

Conserver les données brutes, les lignes rejetées et la raison de chaque correction. En ML, séparer entraînement et test avant d'apprendre une imputation ou un seuil statistique. La qualité est une boucle : l'EDA est à nouveau utile après correction.

!!! success "Livrable"
    Rapport avant/après, script de nettoyage et journal des décisions.


## Approfondir les traitements

Ne pas traiter toutes les anomalies de la même façon. Chaque sous-chapitre montre les règles, un exemple indépendant et une méthode reproductible.

<div class="dpe-topic-grid" markdown="1">

- [**Valeurs manquantes**](manquantes.md) — moyenne, médiane, mode, interpolation et imputation.
- [**Doublons**](doublons.md) — clé métier, grain, conflits.
- [**Valeurs aberrantes**](aberrantes.md) — IQR, z-score, règles métier.
- [**Formats et cohérence**](formats.md) — unités, dates, validation.

</div>
