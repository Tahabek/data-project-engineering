# Batch, Streaming et Change Data Capture

<div class="dpe-banner"><span>DATA ENGINEERING · INGESTION</span><strong>Batch, Streaming et Change Data Capture</strong><p>Adapter le mode de traitement au besoin de fraîcheur.</p></div>

## 1. Batch et streaming

| Critère | Batch | Streaming |
|---|---|---|
| Exécution | Lots planifiés | Flux continu ou micro-lots |
| Fraîcheur | Minutes à jours selon planning | Faible latence selon architecture |
| Exemple | Rapport quotidien | Détection de panne |
| Complexité | Généralement plus faible | État, retard, ordre, reprise |

Une alerte de sécurité peut nécessiter un flux ; un reporting mensuel n'en a généralement pas besoin. Streaming ne signifie pas temps réel strict.

## 2. CDC

Change Data Capture transmet les changements d'une source : insertions, mises à jour et suppressions. Souvent à partir du journal de transactions (WAL PostgreSQL, binlog MySQL), avec snapshot initial et position de reprise.

<figure class="dpe-webfigure"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 145" role="img" aria-label="Pipeline CDC" style="width:100%;max-width:760px"><rect width="760" height="145" rx="12" fill="#15263a"/><text x="20" y="26" fill="#e1eaf5" font-size="15" font-weight="bold">Pipeline CDC</text><rect x="20" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#83b9fd"/><text x="102" y="73" text-anchor="middle" fill="#83b9fd" font-size="14" font-weight="bold">OLTP</text><text x="102" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Journal WAL</text><path d="M186 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="200" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#6ee7d2"/><text x="282" y="73" text-anchor="middle" fill="#6ee7d2" font-size="14" font-weight="bold">Connecteur</text><text x="282" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Debezium</text><path d="M366 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="380" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#c0a5ff"/><text x="462" y="73" text-anchor="middle" fill="#c0a5ff" font-size="14" font-weight="bold">Broker</text><text x="462" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Kafka</text><path d="M546 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="560" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#ffbf70"/><text x="642" y="73" text-anchor="middle" fill="#ffbf70" font-size="14" font-weight="bold">Destination</text><text x="642" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Upsert / delete</text></svg><figcaption>Schéma pédagogique original — Pipeline CDC.</figcaption></figure>

L'événement peut porter une clé, un type d'opération, une version et une image avant/après. Gérer les suppressions, évolutions de schéma, retards et doublons. Ne pas supposer une livraison exactement une fois de bout en bout sans vérifier chaque composant.

## 3. Temps événement et temps traitement

Une mesure émise à 12:00 mais reçue à 12:04 a un retard de 4 min. Une fenêtre horaire peut recevoir des données tardives ; définir une watermark et une politique de correction. La watermark est une estimation de progression, pas une preuve qu'aucun événement ancien n'arrivera.

??? question "Un dashboard doit être frais à 24 h. Le streaming est-il obligatoire ?"
    Non. Un batch quotidien fiable peut satisfaire le SLA, avec moins de complexité.

Documentation : [Debezium](https://debezium.io/documentation/) · [Spark Structured Streaming](https://spark.apache.org/docs/latest/streaming/index.html).
