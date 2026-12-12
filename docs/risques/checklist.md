# Audit opérationnel et gestion des risques

<div class="dpe-banner"><span>DATA & AI RISK · CONTROLS</span><strong>Audit opérationnel et gestion des risques</strong><p>Construire une preuve de maîtrise avant et après le déploiement.</p></div>

## 1. Cinq activités de gestion

1. Inventorier données, systèmes, usages, responsables et fournisseurs.
2. Évaluer impacts, vraisemblance et contrôles existants.
3. Réduire les risques par contrôles techniques et organisationnels.
4. Déployer progressivement avec surveillance, alertes et rollback.
5. Réévaluer lors d'un changement important et selon une cadence définie.

## 2. Checklist avant mise en production

| Contrôle | Preuve attendue |
|---|---|
| Finalité, base légale et droits | Registre et analyse applicable |
| Qualité, provenance et accès | Catalogue, lineage, tests, matrice des droits |
| Performance et biais | Rapport d'évaluation et limites |
| Sécurité et outils | Tests autorisés, contrôles d'accès, validation sorties |
| Documentation | Model card, version, dépendances |
| Supervision humaine | Rôle, procédure de contestation, seuil d'escalade |
| Incident et reprise | Runbook, exercices et rollback |
| Fournisseurs | Contrats, rétention, traitement des données |

Une model card décrit usage prévu, données/évaluation pertinentes, limites et versions. Une datasheet décrit provenance, collecte, composition et usages d'un dataset. Ne pas publier des informations sensibles dans ces documents.

## 3. Exercice corrigé

Un assistant RH répond à partir de documents internes. Il peut consulter toutes les fiches et envoyer des e-mails sans confirmation.

??? question "Proposer quatre contrôles avant un pilote."
    Limiter la recherche aux documents autorisés par utilisateur ; retirer les droits d'envoi ou demander validation explicite ; évaluer confidentialité et injections ; journaliser de manière minimisée et prévoir une procédure d'incident. Examiner aussi RGPD et classification AI Act selon les fonctions réelles.
