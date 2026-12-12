# DataOps, MLOps, LLMOps et monitoring

<div class="dpe-banner"><span>PRODUCTION · OPERATIONS</span><strong>DataOps, MLOps, LLMOps et monitoring</strong><p>Passer du notebook à une solution reproductible, observable et réversible.</p></div>

## 1. Trois disciplines complémentaires

| Discipline | Artefacts suivis | Contrôles |
|---|---|---|
| DataOps | Sources, schémas, pipelines | Fraîcheur, qualité, lineage |
| MLOps | Données, features, modèles | Versions, validation, drift |
| LLMOps | Prompts, modèles, index, outils | Coût, latence, sources, sécurité |

<figure class="dpe-webfigure"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 145" role="img" aria-label="Boucle de production" style="width:100%;max-width:760px"><rect width="760" height="145" rx="12" fill="#15263a"/><text x="20" y="26" fill="#e1eaf5" font-size="15" font-weight="bold">Boucle de production</text><rect x="20" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#83b9fd"/><text x="102" y="73" text-anchor="middle" fill="#83b9fd" font-size="14" font-weight="bold">Build</text><text x="102" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Code / versions</text><path d="M186 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="200" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#6ee7d2"/><text x="282" y="73" text-anchor="middle" fill="#6ee7d2" font-size="14" font-weight="bold">Test</text><text x="282" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Qualité / sécurité</text><path d="M366 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="380" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#c0a5ff"/><text x="462" y="73" text-anchor="middle" fill="#c0a5ff" font-size="14" font-weight="bold">Deploy</text><text x="462" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Canary / contrôle</text><path d="M546 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="560" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#ffbf70"/><text x="642" y="73" text-anchor="middle" fill="#ffbf70" font-size="14" font-weight="bold">Monitor</text><text x="642" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Alertes / rollback</text></svg><figcaption>Schéma pédagogique original — Boucle de production.</figcaption></figure>

## 2. Data drift et concept drift

Data drift : distribution des entrées change (P(X)). Concept drift : relation entre entrée et cible change (P(Y|X)). Une variation du taux de défaut ou des performances peut aussi résulter d'un changement de population, de collecte ou de labels. Un test de drift ne prouve pas une dégradation du modèle ; vérifier sur labels disponibles.

## 3. Observabilité

| Indicateur | Exemple de seuil pédagogique | Action |
|---|---|---|
| Fraîcheur des données | Retard > 2 h | Vérifier source et ingestion |
| Taux de requêtes en erreur | > 2 % sur 15 min | Alerter et investiguer |
| Latence p95 | > 2 s | Examiner saturation |
| Coût par réponse | > budget défini | Limiter consommation |
| Exactitude sur jeu évalué | Baisse > 5 points | Examiner versions et données |
| Réponses non fondées | Hausse sur échantillon annoté | Revoir retrieval et prompt |

Les seuils sont fictifs ; définir SLI (mesure), SLO (objectif) et SLA (engagement contractuel éventuel) selon l'usage. Les hallucinations ne sont pas directement observables sans un protocole d'évaluation.

## 4. Déploiement progressif

Shadow : exécuter sans servir le résultat ; canary : exposer une petite part du trafic ; blue/green : basculer entre environnements. Rollback : revenir à une version compatible, y compris schéma, index et modèle. CI/CD automatise tests et livraison, sans remplacer la validation humaine des changements sensibles.

??? question "Le coût par requête double après un changement de prompt, l'exactitude reste identique. Que faire ?"
    Comparer longueurs d'entrée/sortie, appels outils et volume ; vérifier l'intérêt métier du changement, fixer des budgets, réduire le contexte ou revenir à la version précédente.
