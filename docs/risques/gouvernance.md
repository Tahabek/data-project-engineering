# Data Governance, qualité et lineage

<div class="dpe-banner"><span>DATA & AI RISK · GOVERNANCE</span><strong>Data Governance, qualité et lineage</strong><p>Savoir qui possède les données, d'où elles viennent et qui peut les utiliser.</p></div>

## 1. Les rôles

Data owner : responsabilité métier et arbitrage ; data steward : définitions et qualité ; data engineer : mise en œuvre ; DPO : conseil et surveillance RGPD lorsqu'applicable ; RSSI : sécurité. Les responsabilités exactes dépendent de l'organisation.

## 2. Catalogue, lineage et contrats

<figure class="dpe-webfigure"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 145" role="img" aria-label="Traçabilité d'un KPI" style="width:100%;max-width:760px"><rect width="760" height="145" rx="12" fill="#15263a"/><text x="20" y="26" fill="#e1eaf5" font-size="15" font-weight="bold">Traçabilité d'un KPI</text><rect x="20" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#83b9fd"/><text x="102" y="73" text-anchor="middle" fill="#83b9fd" font-size="14" font-weight="bold">Source</text><text x="102" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">API et licence</text><path d="M186 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="200" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#6ee7d2"/><text x="282" y="73" text-anchor="middle" fill="#6ee7d2" font-size="14" font-weight="bold">Bronze</text><text x="282" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Lot et version</text><path d="M366 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="380" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#c0a5ff"/><text x="462" y="73" text-anchor="middle" fill="#c0a5ff" font-size="14" font-weight="bold">Silver</text><text x="462" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Règles et tests</text><path d="M546 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="560" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#ffbf70"/><text x="642" y="73" text-anchor="middle" fill="#ffbf70" font-size="14" font-weight="bold">Gold</text><text x="642" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">KPI et owner</text></svg><figcaption>Schéma pédagogique original — Traçabilité d'un KPI.</figcaption></figure>

Le catalogue décrit les jeux de données ; le lineage relie sources, transformations et usages ; le data contract formalise schéma, fraîcheur, règles et responsabilités. Un dictionnaire de données explique les colonnes, unités et valeurs autorisées.

| Dimension | Exemple de contrôle |
|---|---|
| Complétude | Taux de valeurs requises présentes |
| Unicité | ID unique au grain défini |
| Validité | Date et domaine autorisés |
| Cohérence | Montant net compatible avec brut |
| Fraîcheur | Dernier lot dans le SLA |
| Exactitude | Comparaison à une source de référence |

## 3. Confidentialité et accès

RBAC attribue les permissions selon des rôles ; ABAC selon des attributs et contexte. Chiffrement au repos/en transit, séparation des secrets, moindre privilège, journalisation contrôlée et durée de conservation adaptée. Pseudonymiser remplace des identifiants mais ne rend pas nécessairement les données anonymes.

??? question "Un KPI est faux : quel document aide à retrouver la transformation fautive ?"
    Le lineage, associé aux versions de pipeline, logs et contrôles qualité. Le catalogue seul décrit le jeu, sans forcément expliquer chaque transformation.
