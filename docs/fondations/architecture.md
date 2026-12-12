# Stocker et architecturer

<div class="dpe">
<article class="chapter" id="architecture" style="--accent:#76baff"><header class="chapter-head"><div class="eyebrow">CYCLE DATA · 03</div><h2>Stocker et architecturer</h2><p>Séparer données brutes, transformations et résultats.</p></header></article>
<figure class="visual"><svg viewBox="0 0 760 180" role="img" aria-label="Architecture analytique minimale" xmlns="http://www.w3.org/2000/svg"><title>Architecture analytique minimale</title><text x="25" y="34" font-size="18" fill="#eaf4ff" text-anchor="start" font-weight="700">Architecture analytique minimale</text><rect x="25.0" y="65" width="159.5" height="82" rx="12" fill="#76baff" fill-opacity=".09" stroke="#76baff"/><text x="104.75" y="96" font-size="16" fill="#76baff" text-anchor="middle" font-weight="700">Sources</text><text x="104.75" y="119" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">API / fichiers</text><path d="M188.5 106 L204.5 106" stroke="#87a0be" stroke-width="2" fill="none"/><circle cx="204.5" cy="106" r="3" fill="#87a0be"/><rect x="208.5" y="65" width="159.5" height="82" rx="12" fill="#6ee7d2" fill-opacity=".09" stroke="#6ee7d2"/><text x="288.25" y="96" font-size="16" fill="#6ee7d2" text-anchor="middle" font-weight="700">Ingestion</text><text x="288.25" y="119" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">ETL ou ELT</text><path d="M372.0 106 L388.0 106" stroke="#87a0be" stroke-width="2" fill="none"/><circle cx="388.0" cy="106" r="3" fill="#87a0be"/><rect x="392.0" y="65" width="159.5" height="82" rx="12" fill="#c0a5ff" fill-opacity=".09" stroke="#c0a5ff"/><text x="471.75" y="96" font-size="16" fill="#c0a5ff" text-anchor="middle" font-weight="700">Stockage</text><text x="471.75" y="119" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">SQL / fichiers</text><path d="M555.5 106 L571.5 106" stroke="#87a0be" stroke-width="2" fill="none"/><circle cx="571.5" cy="106" r="3" fill="#87a0be"/><rect x="575.5" y="65" width="159.5" height="82" rx="12" fill="#f5c27b" fill-opacity=".09" stroke="#f5c27b"/><text x="655.25" y="96" font-size="16" fill="#f5c27b" text-anchor="middle" font-weight="700">Restitution</text><text x="655.25" y="119" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">BI / analyse</text></svg><figcaption>ETL : transformer avant de charger dans la cible. ELT : charger puis transformer dans la cible.</figcaption></figure>
</div>

## 1. Choisir le stockage adapté

Le stockage est une décision de conception, pas une compétition d'outils. Un CSV ou Parquet peut suffire pour un petit projet ; une base SQL facilite les requêtes et contraintes. Un entrepôt permet les analyses historiques et multi-sources.

| Solution | Quand l'utiliser | Limite |
|---|---|---|
| CSV | échange simple et petit volume | pas de contraintes de type |
| Parquet | tables analytiques volumineuses | pas de mise à jour ligne par ligne simple |
| PostgreSQL | données relationnelles, jointures, clés | administration et schéma |
| Data warehouse | analyses centralisées et historiques | coûts et conception |
| Data lake | formats et volumes variés | gouvernance indispensable |

## 2. Comprendre ETL et ELT

<div class="dpe"><div class="flow-compare"><div><strong>ETL</strong><span>Extraire</span><i>→</i><span>Transformer</span><i>→</i><span>Charger</span></div><div><strong>ELT</strong><span>Extraire</span><i>→</i><span>Charger</span><i>→</i><span>Transformer</span></div></div></div>

ETL transforme avant de charger dans la destination analytique. ELT charge d'abord dans une plateforme capable d'effectuer les transformations. Dans les deux cas, on garde une traçabilité et des contrôles.

## 3. Modéliser les relations

Exemple indépendant : une table clients (1 ligne par client) et une table commandes (plusieurs lignes par client). La clé étrangère permet de relier les deux.

<div class="dpe"><div class="flow-compare"><div><span>CLIENTS<br>client_id · PK</span><i>1 → N</i><span>COMMANDES<br>client_id · FK</span></div></div></div>

```sql
-- Vérifier le grain et calculer un total par client
SELECT client_id, SUM(montant) AS total
FROM commandes
GROUP BY client_id;
```

La requête produit une ligne par client présent dans les commandes. Une jointure mal conçue peut dupliquer les montants.

## 4. Concevoir un pipeline reproductible

Organisez votre dépôt en scripts d'ingestion, de contrôle, de transformation et de restitution. Documentez les dépendances, les chemins et les versions. Utilisez des variables d'environnement pour les secrets et ne les mettez pas sur GitHub.

!!! success "Livrable"
    Schéma d'architecture, modèle de données et justification des technologies choisies.


## Architecture en situation réelle : ELT

<figure class="dpe-webfigure"><a href="https://commons.wikimedia.org/wiki/File:ELT_Diagram.png"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/ELT_Diagram.png" alt="Architecture ELT : les données sont chargées dans l'entrepôt avant transformation" loading="lazy" referrerpolicy="no-referrer"></a><figcaption>Architecture ELT : les données sont chargées dans l'entrepôt avant transformation — SudhaNandhini, Wikimedia Commons, CC BY-SA 4.0. <a href="https://commons.wikimedia.org/wiki/File:ELT_Diagram.png">Source et licence</a>. Figure non modifiée.</figcaption></figure>

Dans un ETL, le traitement précède le chargement dans la destination analytique. Dans un ELT, le traitement s'effectue après le chargement. Choisir selon la capacité de calcul, les contraintes de confidentialité et le besoin de conserver le brut. Dans un petit projet, CSV + pandas + SQLite peuvent suffire. Ne pas imposer un entrepôt distribué sans besoin.

## Approfondir les architectures

[OLTP et OLAP](../architecture/modeles.md) · [Warehouse, Lake et Lakehouse](../architecture/stockage.md) · [Schémas en étoile et flocon](../architecture/dimensionnel.md).
