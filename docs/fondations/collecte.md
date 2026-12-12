# Collecter et comprendre les sources

<div class="dpe">
<article class="chapter" id="collecte" style="--accent:#76baff"><header class="chapter-head"><div class="eyebrow">CYCLE DATA · 02</div><h2>Collecter et comprendre les sources</h2><p>Savoir d'où vient chaque information.</p></header></article>
<figure class="visual"><svg viewBox="0 0 760 180" role="img" aria-label="Chaîne d’acquisition" xmlns="http://www.w3.org/2000/svg"><title>Chaîne d’acquisition</title><text x="25" y="34" font-size="18" fill="#eaf4ff" text-anchor="start" font-weight="700">Chaîne d’acquisition</text><rect x="25.0" y="65" width="159.5" height="82" rx="12" fill="#76baff" fill-opacity=".09" stroke="#76baff"/><text x="104.75" y="96" font-size="16" fill="#76baff" text-anchor="middle" font-weight="700">Sources</text><text x="104.75" y="119" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">CSV / API / SQL</text><path d="M188.5 106 L204.5 106" stroke="#87a0be" stroke-width="2" fill="none"/><circle cx="204.5" cy="106" r="3" fill="#87a0be"/><rect x="208.5" y="65" width="159.5" height="82" rx="12" fill="#6ee7d2" fill-opacity=".09" stroke="#6ee7d2"/><text x="288.25" y="96" font-size="16" fill="#6ee7d2" text-anchor="middle" font-weight="700">Ingestion</text><text x="288.25" y="119" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">Lecture contrôlée</text><path d="M372.0 106 L388.0 106" stroke="#87a0be" stroke-width="2" fill="none"/><circle cx="388.0" cy="106" r="3" fill="#87a0be"/><rect x="392.0" y="65" width="159.5" height="82" rx="12" fill="#c0a5ff" fill-opacity=".09" stroke="#c0a5ff"/><text x="471.75" y="96" font-size="16" fill="#c0a5ff" text-anchor="middle" font-weight="700">Zone brute</text><text x="471.75" y="119" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">Copie horodatée</text><path d="M555.5 106 L571.5 106" stroke="#87a0be" stroke-width="2" fill="none"/><circle cx="571.5" cy="106" r="3" fill="#87a0be"/><rect x="575.5" y="65" width="159.5" height="82" rx="12" fill="#f5c27b" fill-opacity=".09" stroke="#f5c27b"/><text x="655.25" y="96" font-size="16" fill="#f5c27b" text-anchor="middle" font-weight="700">Catalogue</text><text x="655.25" y="119" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">Origine et schéma</text></svg><figcaption>Conserver une copie brute autorisée et documenter les transformations.</figcaption></figure>
</div>

## 1. Identifier la source

Une source peut être un fichier, une API, une base SQL ou un flux d'événements. Avant de l'utiliser, comprendre le **grain** : une ligne correspond-elle à un client, un événement, un jour ou une transaction ?

| Source | À vérifier | Risque courant |
|---|---|---|
| CSV / Excel | séparateur, encodage, colonnes, unités | dates ou nombres lus comme texte |
| API REST | pagination, erreurs, quotas, licence | ne récupérer que la première page |
| SQL | clés, cardinalités, droits de lecture | multiplier les lignes avec une jointure |
| Open Data | documentation, licence, couverture | comparer des périodes incompatibles |

## 2. Examiner un fichier


```python
# DPE_EXEC
from io import StringIO
import pandas as pd

# Un petit fichier fictif indépendant.
source = StringIO("id,ville,mesure\n1,Laval,12\n2,Rennes,8\n3,Laval,15")
df = pd.read_csv(source)
# Vérifier le nombre de lignes, de colonnes et les types.
print("Dimensions :", df.shape)
print("Identifiants uniques :", df["id"].nunique())
print("Villes :", df["ville"].nunique())
```

<div class="dpe"><div class="codebox"><div class="consolehead">SORTIE ATTENDUE · VÉRIFIÉE PAR CI</div><pre>Dimensions : (3, 3)
Identifiants uniques : 3
Villes : 2</pre></div></div>


## 3. Construire le dictionnaire des données

| Champ | Type | Sens | Règle |
|---|---|---|---|
| id | entier | identifiant de mesure | unique, non nul |
| ville | catégorie | lieu de la mesure | nomenclature validée |
| mesure | numérique | grandeur observée | unité et domaine documentés |

Documenter aussi la date d'extraction, la version de la source, les champs sensibles et les restrictions de réutilisation. Conserver une copie brute autorisée, sans la modifier à la main.

## 4. Contrôler la représentativité

Une source volumineuse n'est pas forcément représentative : si un capteur ne fonctionne que le jour, l'échantillon ne décrit pas la nuit. Vérifiez la couverture temporelle et géographique, le taux de collecte et les catégories absentes.

!!! success "Livrable"
    Catalogue de sources, dictionnaire des variables, échantillon brut autorisé et script d'acquisition reproductible.

## Approfondir les modes d'ingestion

[Batch, Streaming et CDC](../pipelines/streaming.md) · [ETL, ELT et orchestration](../pipelines/etl.md).
