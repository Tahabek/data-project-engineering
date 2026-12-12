# Types de données, OLTP, OLAP et ACID

<div class="dpe-banner"><span>DATA ARCHITECTURE · DATABASES</span><strong>Types de données, OLTP, OLAP et ACID</strong><p>Choisir un système selon la charge de travail et les garanties nécessaires.</p></div>

## 1. Structure et formats

| Famille | Exemple | Remarque |
|---|---|---|
| Structurée | Table relationnelle, CSV avec schéma | Types et contraintes explicites |
| Semi-structurée | JSON, XML, logs | Structure flexible, pas forcément sans schéma |
| Non structurée | Image, audio, texte libre | Métadonnées structurables |

Parquet est un format colonne avec schéma intégré, capable de représenter des structures imbriquées ; il ne signifie pas automatiquement « semi-structuré ». Un fichier CSV ne garantit pas les types ou les contraintes.

## 2. OLTP versus OLAP

<figure class="dpe-webfigure"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 145" role="img" aria-label="Deux charges de travail complémentaires" style="width:100%;max-width:760px"><rect width="760" height="145" rx="12" fill="#15263a"/><text x="20" y="26" fill="#e1eaf5" font-size="15" font-weight="bold">Deux charges de travail complémentaires</text><rect x="20" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#83b9fd"/><text x="102" y="73" text-anchor="middle" fill="#83b9fd" font-size="14" font-weight="bold">OLTP</text><text x="102" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Commandes / paiements</text><path d="M186 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="200" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#6ee7d2"/><text x="282" y="73" text-anchor="middle" fill="#6ee7d2" font-size="14" font-weight="bold">Ingestion</text><text x="282" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Flux / lots</text><path d="M366 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="380" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#c0a5ff"/><text x="462" y="73" text-anchor="middle" fill="#c0a5ff" font-size="14" font-weight="bold">OLAP</text><text x="462" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Historique / agrégats</text><path d="M546 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="560" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#ffbf70"/><text x="642" y="73" text-anchor="middle" fill="#ffbf70" font-size="14" font-weight="bold">BI</text><text x="642" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Décisions / KPI</text></svg><figcaption>Schéma pédagogique original — Deux charges de travail complémentaires.</figcaption></figure>

| Critère | OLTP | OLAP |
|---|---|---|
| Opérations | Petites lectures/écritures | Scans et agrégations |
| Données | État opérationnel | Historique analytique |
| Organisation | Souvent normalisée, lignes | Souvent dimensionnelle, colonnes |
| Latence | Faible pour transaction | Dépend du volume et requête |
| Exemple | PostgreSQL applicatif | Entrepôt analytique |

ACID : atomicité (tout ou rien), cohérence (contraintes), isolation (interactions concurrentes), durabilité (transaction validée persiste selon garanties). La normalisation réduit les redondances et anomalies de mise à jour ; la dénormalisation facilite certaines lectures. OLTP et OLAP sont des usages, non des catégories exclusives de produits.

## 3. SQL comparatif

~~~sql
-- Transaction opérationnelle
BEGIN;
UPDATE comptes SET solde = solde - 20 WHERE id = 1;
UPDATE comptes SET solde = solde + 20 WHERE id = 2;
COMMIT;
-- Lecture analytique
SELECT mois, SUM(montant) AS total
FROM ventes GROUP BY mois;
~~~

L'exemple de transfert suppose des contrôles de solde, d'existence, d'autorisation et d'isolation adaptés ; ce n'est pas un code bancaire prêt pour la production.

??? question "Pourquoi éviter un dashboard lourd sur la base de production ?"
    Les scans et agrégations peuvent consommer les ressources nécessaires aux transactions. Une réplique ou un stockage analytique dédié réduit ce risque, avec un compromis de fraîcheur.
