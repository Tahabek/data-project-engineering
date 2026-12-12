# Data Warehouse, Data Lake et Lakehouse

<div class="dpe-banner"><span>DATA ARCHITECTURE · STORAGE</span><strong>Data Warehouse, Data Lake et Lakehouse</strong><p>Comparer les paradigmes et éviter de surdimensionner une solution.</p></div>

## 1. Comparatif

| Critère | Warehouse | Lake | Lakehouse |
|---|---|---|---|
| Finalité | SQL, BI, données gouvernées | Stockage flexible, exploration | BI et ML sur tables du lake |
| Support | Entrepôt géré ou moteur SQL | Stockage objet ou fichiers | Stockage + formats de table + moteurs |
| Schéma | Souvent imposé à l'écriture | Souvent interprété à la lecture | Schéma et évolution gouvernés |
| Garanties | Dépendent du moteur | Fichiers seuls : garanties limitées | Transactions selon format et moteur |
| Risque | Coûts, dépendance fournisseur | Data swamp | Complexité d'exploitation |

Un lakehouse peut utiliser Iceberg, Delta Lake ou Hudi. Ces formats de table ne sont pas des moteurs SQL et ne garantissent pas toutes les mêmes fonctionnalités selon l'implémentation.

## 2. Medallion : Bronze, Silver, Gold

<figure class="dpe-webfigure"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 145" role="img" aria-label="Architecture Medallion" style="width:100%;max-width:760px"><rect width="760" height="145" rx="12" fill="#15263a"/><text x="20" y="26" fill="#e1eaf5" font-size="15" font-weight="bold">Architecture Medallion</text><rect x="20" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#83b9fd"/><text x="102" y="73" text-anchor="middle" fill="#83b9fd" font-size="14" font-weight="bold">Sources</text><text x="102" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">API / événements</text><path d="M186 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="200" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#6ee7d2"/><text x="282" y="73" text-anchor="middle" fill="#6ee7d2" font-size="14" font-weight="bold">Bronze</text><text x="282" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Brut et provenance</text><path d="M366 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="380" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#c0a5ff"/><text x="462" y="73" text-anchor="middle" fill="#c0a5ff" font-size="14" font-weight="bold">Silver</text><text x="462" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Qualité et clés</text><path d="M546 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="560" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#ffbf70"/><text x="642" y="73" text-anchor="middle" fill="#ffbf70" font-size="14" font-weight="bold">Gold</text><text x="642" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">KPI / marts</text></svg><figcaption>Schéma pédagogique original — Architecture Medallion.</figcaption></figure>

- Bronze conserve les données sources et métadonnées dans la limite des droits et durées de conservation.
- Silver valide types, clés, doublons et règles métier ; les erreurs peuvent être isolées.
- Gold expose des faits, dimensions et agrégats définis pour les usages.

Exemple : fichier de commandes → copie horodatée → commandes dédupliquées et typées → chiffre d'affaires net par mois. La séparation facilite le rejeu, mais ne dispense pas de suppression légale ou de contrôle d'accès.

## 3. Choisir selon le besoin

Pour 20 000 lignes et un dashboard quotidien, PostgreSQL ou DuckDB peut suffire. Pour images, historiques massifs et plusieurs usages, envisager stockage objet et formats colonne. Pour un accès SQL gouverné à grande échelle, évaluer warehouse ou lakehouse. Comparer coût total, compétences, latence, reprise et portabilité.

??? question "Faut-il construire un Lakehouse pour chaque projet étudiant ?"
    Non. Choisir l'architecture la plus simple qui satisfait les besoins mesurés.

Documentation : [Apache Iceberg](https://iceberg.apache.org/docs/latest/) · [Delta Lake](https://docs.delta.io/) · [Apache Hudi](https://hudi.apache.org/docs/overview/).
