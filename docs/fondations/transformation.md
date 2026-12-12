# Transformer et intégrer

<div class="dpe">
<article class="chapter" id="transformation" style="--accent:#76baff"><header class="chapter-head"><div class="eyebrow">CYCLE DATA · 06</div><h2>Transformer et intégrer</h2><p>Créer les tables analytiques dont le projet a besoin.</p></header></article>
<figure class="visual"><svg viewBox="0 0 760 180" role="img" aria-label="Préparation reproductible" xmlns="http://www.w3.org/2000/svg"><title>Préparation reproductible</title><text x="25" y="34" font-size="18" fill="#eaf4ff" text-anchor="start" font-weight="700">Préparation reproductible</text><rect x="25.0" y="65" width="159.5" height="82" rx="12" fill="#76baff" fill-opacity=".09" stroke="#76baff"/><text x="104.75" y="96" font-size="16" fill="#76baff" text-anchor="middle" font-weight="700">Données brutes</text><text x="104.75" y="119" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">Types et clés</text><path d="M188.5 106 L204.5 106" stroke="#87a0be" stroke-width="2" fill="none"/><circle cx="204.5" cy="106" r="3" fill="#87a0be"/><rect x="208.5" y="65" width="159.5" height="82" rx="12" fill="#6ee7d2" fill-opacity=".09" stroke="#6ee7d2"/><text x="288.25" y="96" font-size="16" fill="#6ee7d2" text-anchor="middle" font-weight="700">Jointures</text><text x="288.25" y="119" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">Relations vérifiées</text><path d="M372.0 106 L388.0 106" stroke="#87a0be" stroke-width="2" fill="none"/><circle cx="388.0" cy="106" r="3" fill="#87a0be"/><rect x="392.0" y="65" width="159.5" height="82" rx="12" fill="#c0a5ff" fill-opacity=".09" stroke="#c0a5ff"/><text x="471.75" y="96" font-size="16" fill="#c0a5ff" text-anchor="middle" font-weight="700">Agrégations</text><text x="471.75" y="119" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">Grain défini</text><path d="M555.5 106 L571.5 106" stroke="#87a0be" stroke-width="2" fill="none"/><circle cx="571.5" cy="106" r="3" fill="#87a0be"/><rect x="575.5" y="65" width="159.5" height="82" rx="12" fill="#f5c27b" fill-opacity=".09" stroke="#f5c27b"/><text x="655.25" y="96" font-size="16" fill="#f5c27b" text-anchor="middle" font-weight="700">Table finale</text><text x="655.25" y="119" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">Contrat stable</text></svg><figcaption>Vérifier les cardinalités des jointures et les totaux avant et après.</figcaption></figure>
</div>

## 1. Préparer les données pour la question

Après la qualité viennent les transformations : filtrer, calculer, regrouper, joindre et changer le grain. Chaque opération doit avoir un objectif clair.

| Opération | Exemple | Risque |
|---|---|---|
| Filtrer | conserver une période | modifier la population cible |
| Agréger | somme par mois | masquer la variabilité |
| Joindre | rattacher la catégorie produit | multiplication de lignes |
| Calculer | marge = vente − coût | unité ou donnée absente |
| Encoder | catégorie → variables numériques | incohérence entre train et test |

## 2. Jointure et agrégation


```python
# DPE_EXEC
import pandas as pd
clients = pd.DataFrame({"id": [1,2], "ville": ["Laval","Rennes"]})
ventes = pd.DataFrame({"id": [1,1,2], "montant": [10,20,15]})
# Vérifier la cardinalité : plusieurs ventes pour un client.
joint = ventes.merge(clients, on="id", how="left", validate="many_to_one")
totaux = joint.groupby("ville")["montant"].sum()
print("Lignes :", len(joint))
print("Laval :", totaux["Laval"])
print("Rennes :", totaux["Rennes"])
```

<div class="dpe"><div class="codebox"><div class="consolehead">SORTIE ATTENDUE · VÉRIFIÉE PAR CI</div><pre>Lignes : 3
Laval : 30
Rennes : 15</pre></div></div>


## 3. Préparer des variables pour le ML (si pertinent)

Le feature engineering crée des variables utiles à partir des informations disponibles au moment de la prédiction. Exemple : heure de la journée à partir d'une date, ou moyenne des mesures passées. Une donnée connue uniquement après l'événement ne doit pas servir à le prédire.

Standardiser peut aider les méthodes à distance (KNN, K-Means) ; les arbres n'en ont généralement pas besoin. Ajuster les transformations apprises sur le train uniquement.

## 4. Vérifier la transformation

Comparer le nombre de lignes, les clés, les totaux, les distributions et les valeurs manquantes avant/après. Une transformation doit être rejouable sur les prochaines données.

!!! success "Livrable"
    Table analytique documentée, transformations versionnées et contrôles automatiques.

## Approfondir l'intégration

[ETL, ELT et idempotence](../pipelines/etl.md) · [Gouvernance et lineage](../risques/gouvernance.md).
