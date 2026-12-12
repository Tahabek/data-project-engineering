# 02 · Cycle de vie d'un projet Data

<div class="dpe-banner"><span>DATA PROJECT LIFECYCLE</span><strong>Du problème métier à la décision.</strong><p>Le cycle est itératif : une anomalie découverte pendant l'analyse peut imposer un retour à la collecte ou à la préparation.</p></div>

<figure class="dpe-webfigure"><a href="https://commons.wikimedia.org/wiki/File:Diagramme_du_Processus_CRISP-DM.png"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/Diagramme_du_Processus_CRISP-DM.png" alt="Cycle CRISP-DM en français : les étapes sont liées par des boucles de retour" loading="lazy" referrerpolicy="no-referrer"></a><figcaption>Cycle CRISP-DM en français : les étapes sont liées par des boucles de retour — Abdessamad Derraz, Wikimedia Commons, CC BY-SA 4.0. <a href="https://commons.wikimedia.org/wiki/File:Diagramme_du_Processus_CRISP-DM.png">Source et licence</a>. Figure originale non modifiée.</figcaption></figure>

## Les étapes dans votre projet

<div class="dpe-cycle" markdown="1">

1. [Cadrer le besoin](../fondations/cadrage.md) — question, utilisateur, KPI.
2. [Collecter](../fondations/collecte.md) — sources, licence, couverture.
3. [Organiser](../fondations/architecture.md) — stockage et architecture.
4. [Explorer](../fondations/eda.md) — structure, distributions et anomalies.
5. [Nettoyer](../fondations/qualite.md) — règles et rapport qualité.
6. [Transformer](../fondations/transformation.md) — jointures, agrégations et pipeline.
7. [Analyser](../analytics/analyse.md) — résultats statistiques et interprétation.
8. [Visualiser](../analytics/bi.md) — KPI et dashboard.
9. [Enrichir par le ML](../intelligence/ml.md) ou [l'IA générative](../intelligence/genai.md) si utile.
10. [Déployer et maintenir](../intelligence/production.md) — reproductibilité, surveillance, documentation.

</div>

Les étapes 1–8 constituent un parcours Data classique. L'IA n'est pas nécessaire pour réussir un projet Data. Adapter le périmètre au cahier des charges réel.

## Checkpoint

Pour chaque étape : quelle preuve avez-vous (script, graphique, test, documentation) ? Quel blocage ? Quelle prochaine action mesurable ?

## Références et crédits

Les figures externes sont affichées depuis Wikimedia Commons, avec leur auteur et leur licence. Les simulations utilisent des données fictives indépendantes. Les liens source permettent de consulter les images si leur hébergeur bloque l'affichage.

## Chaque étape doit produire une preuve

| Étape | Question à résoudre | Livrable concret | Critère de passage |
|---|---|---|---|
| Cadrage | Quelle décision améliorer ? | Question métier, KPI, périmètre | Objectif mesurable |
| Collecte | D'où viennent les données ? | Inventaire des sources | Licence et couverture connues |
| Stockage | Comment garder une trace fiable ? | Schéma, zone brute | Brut conservé et versionné |
| EDA | Que contiennent les données ? | Profil statistique, graphiques | Grain et anomalies compris |
| Nettoyage | Quelles corrections sont justifiées ? | Rapport qualité, règles | Comptages avant/après |
| Transformation | Comment préparer les usages ? | Pipeline, table cible | Clés, types et tests cohérents |
| Analyse | Que disent les résultats ? | Indicateurs et hypothèses | Conclusions reliées aux données |
| BI | Comment aider à décider ? | Dashboard et dictionnaire des KPI | Indicateurs interprétables |
| IA (facultative) | Quel gain supplémentaire ? | Baseline, modèle ou assistant évalué | Gain et limites documentés |
| Production | Comment maintenir la solution ? | README, tests, monitoring | Reproduction possible |

!!! warning "Le cycle n'est pas une cascade"
    Si l'EDA révèle des identifiants absents, retourner au cadrage du grain et à la collecte. Si un dashboard révèle des totaux gonflés, examiner les jointures. Si un modèle se dégrade, vérifier le changement de population ou de schéma.

## Mini-cas indépendants

- Commerce : définir le chiffre d'affaires net, puis décider comment traiter les remboursements.
- Industrie : distinguer une panne de capteur d'une mesure physique rare.
- Transport : fixer le seuil de retard et distinguer un trajet annulé d'une durée inconnue.

Ces exemples ne constituent pas un projet fil rouge imposé : chaque groupe applique les mêmes principes à son propre domaine.

## Extension : Business, gouvernance et production

Avant la collecte, si le projet est un produit, valider le marché et le modèle économique : [étude de marché](../business/marche.md), [Canvas](../business/canvas.md) et [GTM](../business/gtm.md). Pour un projet interne, valider la décision métier, l'adoption et le bénéfice opérationnel. La [gouvernance](../risques/gouvernance.md), la [sécurité](../risques/frameworks.md) et la [conformité](../risques/reglementation.md) traversent toutes les étapes. En production, surveiller données, performances et coûts : [DataOps, MLOps, LLMOps](../production/ops.md).
