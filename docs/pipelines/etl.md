# ETL, ELT et Reverse ETL

<div class="dpe-banner"><span>DATA ENGINEERING · PIPELINES</span><strong>ETL, ELT et Reverse ETL</strong><p>Organiser le déplacement et la transformation des données.</p></div>

<figure class="dpe-webfigure"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 145" role="img" aria-label="ETL" style="width:100%;max-width:760px"><rect width="760" height="145" rx="12" fill="#15263a"/><text x="20" y="26" fill="#e1eaf5" font-size="15" font-weight="bold">ETL</text><rect x="20" y="48" width="224" height="67" rx="8" fill="#243b52" stroke="#83b9fd"/><text x="132" y="73" text-anchor="middle" fill="#83b9fd" font-size="14" font-weight="bold">Extract</text><text x="132" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Source</text><path d="M246 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="260" y="48" width="224" height="67" rx="8" fill="#243b52" stroke="#6ee7d2"/><text x="372" y="73" text-anchor="middle" fill="#6ee7d2" font-size="14" font-weight="bold">Transform</text><text x="372" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Moteur intermédiaire</text><path d="M486 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="500" y="48" width="224" height="67" rx="8" fill="#243b52" stroke="#c0a5ff"/><text x="612" y="73" text-anchor="middle" fill="#c0a5ff" font-size="14" font-weight="bold">Load</text><text x="612" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Cible analytique</text></svg><figcaption>Schéma pédagogique original — ETL.</figcaption></figure>
<figure class="dpe-webfigure"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 145" role="img" aria-label="ELT" style="width:100%;max-width:760px"><rect width="760" height="145" rx="12" fill="#15263a"/><text x="20" y="26" fill="#e1eaf5" font-size="15" font-weight="bold">ELT</text><rect x="20" y="48" width="224" height="67" rx="8" fill="#243b52" stroke="#83b9fd"/><text x="132" y="73" text-anchor="middle" fill="#83b9fd" font-size="14" font-weight="bold">Extract</text><text x="132" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Source</text><path d="M246 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="260" y="48" width="224" height="67" rx="8" fill="#243b52" stroke="#6ee7d2"/><text x="372" y="73" text-anchor="middle" fill="#6ee7d2" font-size="14" font-weight="bold">Load</text><text x="372" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Stockage cible</text><path d="M486 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="500" y="48" width="224" height="67" rx="8" fill="#243b52" stroke="#c0a5ff"/><text x="612" y="73" text-anchor="middle" fill="#c0a5ff" font-size="14" font-weight="bold">Transform</text><text x="612" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">SQL / moteur cible</text></svg><figcaption>Schéma pédagogique original — ELT.</figcaption></figure>
## 1. Choix

| Approche | Quand | Attention |
|---|---|---|
| ETL | Transformer avant chargement, masquer des données | Moteur intermédiaire et erreurs |
| ELT | Stockage cible performant, besoins multiples | Accès au brut, coût des requêtes |
| Reverse ETL | Réinjecter scores et segments dans CRM | Autorisations, synchronisation |

Une architecture peut combiner les approches. ELT ne justifie pas d'ingérer des données interdites.

## 2. Idempotence

Un rejeu de la même entrée doit produire le même état logique. Éviter l'ajout aveugle ; utiliser une clé stable, un upsert ou un remplacement atomique de partition. Le code SQL suivant illustre PostgreSQL :

~~~sql
INSERT INTO ventes (id, montant)
VALUES (42, 100)
ON CONFLICT (id)
DO UPDATE SET montant = EXCLUDED.montant;
~~~

La clé id doit être unique. Pour des événements ordonnés, ajouter un contrôle de version afin qu'un ancien événement ne remplace pas un plus récent.

## 3. Orchestration

L'orchestrateur planifie les tâches et gère dépendances, retries et alertes. Le moteur de calcul transforme les données ; Airflow, Dagster ou Prefect n'est pas automatiquement le moteur.

<figure class="dpe-webfigure"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 145" role="img" aria-label="DAG simplifié" style="width:100%;max-width:760px"><rect width="760" height="145" rx="12" fill="#15263a"/><text x="20" y="26" fill="#e1eaf5" font-size="15" font-weight="bold">DAG simplifié</text><rect x="20" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#83b9fd"/><text x="102" y="73" text-anchor="middle" fill="#83b9fd" font-size="14" font-weight="bold">Ingestion</text><text x="102" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Tâche A</text><path d="M186 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="200" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#6ee7d2"/><text x="282" y="73" text-anchor="middle" fill="#6ee7d2" font-size="14" font-weight="bold">Validation</text><text x="282" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Tâche B</text><path d="M366 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="380" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#c0a5ff"/><text x="462" y="73" text-anchor="middle" fill="#c0a5ff" font-size="14" font-weight="bold">Transformation</text><text x="462" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Tâche C</text><path d="M546 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="560" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#ffbf70"/><text x="642" y="73" text-anchor="middle" fill="#ffbf70" font-size="14" font-weight="bold">Publication</text><text x="642" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Tâche D</text></svg><figcaption>Schéma pédagogique original — DAG simplifié.</figcaption></figure>

Un DAG est un graphe orienté sans cycle. Prévoir reprise, tests, backfill, logs et paramètres de date.

??? question "Un fichier déjà importé est rejoué après un échec. Comment éviter les doublons ?"
    Clé d'événement ou identifiant de lot stable, écriture idempotente et test de rejeu. Ne pas masquer les conflits de contenu.

Documentation : [Airflow](https://airflow.apache.org/docs/) · [dbt](https://docs.getdbt.com/).
