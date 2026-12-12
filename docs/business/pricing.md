# Monétisation, Pricing et Unit Economics

<div class="dpe-banner"><span>BUSINESS · FINANCE</span><strong>Monétisation, Pricing et Unit Economics</strong><p>Mesurer la viabilité d'un service Data, au-delà de son chiffre d'affaires.</p></div>

## 1. Modèles de revenus

| Modèle | Exemple | Risque principal |
|---|---|---|
| Abonnement SaaS | Prix mensuel par organisation | Churn |
| Usage-based | Prix par document analysé | Coûts variables imprévisibles |
| Freemium | Usage gratuit limité | Faible conversion |
| Licence | Droit d'usage contractuel | Renouvellement et maintenance |
| Commission | Pourcentage d'une transaction | Dépendance au volume |
| Service | Intégration et accompagnement | Capacité humaine |

Le cost-plus part du coût augmenté d'une marge ; le value-based pricing part de la valeur démontrée pour le client. Les quatre questions de Van Westendorp explorent les seuils trop bon marché, bon marché, cher et trop cher. Il s'agit d'une enquête de perception, pas d'une preuve de paiement.

## 2. Calculer les indicateurs

\[
CAC=\frac{\text{Dépenses commerciales et marketing attribuables}}{\text{Nouveaux clients}}
\]

\[
LTV\approx ARPA_{\text{mensuel}}\times m \times \frac{1}{c}
\]

ARPA est le revenu mensuel moyen par compte, m la marge brute et c le churn mensuel exprimé en fraction. Cette approximation suppose notamment un churn constant, un revenu et une marge stables ; elle n'est pas valable lorsque c=0. Une LTV plus rigoureuse utilise des cohortes, la survie et éventuellement l'actualisation.

\[
Payback=\frac{CAC}{ARPA_{\text{mensuel}}\times m}
\]

## 3. Exemple complet

| Donnée | Valeur |
|---|---:|
| Acquisition | 12 000 € pour 30 clients |
| ARPA mensuel | 100 € |
| Marge brute | 80 % |
| Churn mensuel | 4 % |
| CAC | 400 € |
| Marge brute mensuelle/client | 80 € |
| Durée moyenne approximative | 25 mois |
| LTV en marge brute | 2 000 € |
| LTV/CAC | 5 |
| Payback | 5 mois |

Le churn clients = clients perdus pendant la période / clients présents au début, hors nouveaux clients du dénominateur. Le churn de revenus mesure autre chose. MRR est le revenu récurrent mensuel ; ARR peut être approximé par 12 × MRR si la définition du récurrent le permet. ACV est la valeur annuelle d'un contrat.

### Calcul reproductible

~~~python
cac = 12000 / 30
arpa, margin, churn = 100, .8, .04
ltv = arpa * margin / churn
payback = cac / (arpa * margin)
assert (cac, ltv, payback) == (400, 2000, 5)
print(cac, ltv, ltv/cac, payback)
~~~

## 4. Rentabilité globale

Un ratio LTV/CAC de 3 ou un payback de 12 mois sont des repères souvent cités, pas des obligations ni des garanties. Ajouter frais fixes, R&D, impôts, trésorerie, cycle de vente et incertitude. Si les coûts fixes mensuels sont 8 000 € et la contribution unitaire 80 €, il faut 100 clients pour les couvrir, hors autres charges non incluses.

??? question "Si le churn passe à 8 % et les autres hypothèses restent identiques ?"
    LTV = 1 000 € ; ratio = 2,5 ; payback = 5 mois. Le payback initial ne change pas dans ce modèle simplifié, mais la rentabilité long terme diminue.
