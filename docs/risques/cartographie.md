# Cartographie des risques Data et IA

<div class="dpe-banner"><span>DATA & AI RISK · ASSESSMENT</span><strong>Cartographie des risques Data et IA</strong><p>Identifier la menace, ses effets, les contrôles et les preuves.</p></div>

## 1. Risques et mesures

| Risque | Exemple | Contrôle |
|---|---|---|
| Qualité | Valeurs manquantes ou obsolètes | Tests et suivi fraîcheur |
| Confidentialité | Logs avec données personnelles | Masquage, accès, rétention |
| Poisoning | Données d'entraînement altérées | Provenance, validation, versionnement |
| Biais | Erreurs inégales entre groupes | Tests contextualisés, revue métier |
| Hallucination | Réponse non fondée | Sources, abstention, évaluation |
| Drift | Population ou relation cible change | Monitoring et labels |
| Opacité | Décision non compréhensible | Explications adaptées, documentation |
| Extraction/inversion | Fuite de modèle ou d'informations | Limites d'accès, audit et tests |

SHAP et LIME peuvent éclairer certaines prédictions mais n'établissent pas une causalité et ne garantissent pas l'explicabilité suffisante.

## 2. Registre de risques

Définir une échelle locale de 1 à 5 pour vraisemblance et impact. Le produit est un score ordinal de priorisation, pas une probabilité ni une perte attendue en euros.

| Risque | P | I | Score | Contrôle | Responsable | Résiduel P×I |
|---|---:|---:|---:|---|---|---:|
| Fuite de logs | 4 | 5 | 20 | Masquage + RBAC | RSSI | 2×5=10 |
| Retard de lot | 3 | 3 | 9 | Alertes et reprise | Data engineer | 1×3=3 |
| Réponse erronée | 4 | 4 | 16 | Sources + revue | Product owner | 2×4=8 |

Réévaluer avec des preuves. Certains impacts humains graves exigent une action même si leur score est faible. Définir critères d'acceptation et escalade ; l'évaluation résiduelle n'est pas une garantie.

## 3. Tests et réduction du risque

Tester la robustesse, cas limites, performance par groupe, cas hors distribution, droits d'accès et défaillance d'outils. Red teaming : tests autorisés dans un environnement isolé, sans exposer de secrets ni systèmes tiers. Documenter les limites et le risque résiduel.

??? question "Un modèle a 95 % d'accuracy mais échoue souvent sur un groupe minoritaire. Est-il validé ?"
    Pas sur ce seul chiffre. Examiner effectifs, erreurs par groupe, impacts, intervalles d'incertitude, critères d'équité pertinents et mesures correctives.
