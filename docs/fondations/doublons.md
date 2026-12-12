# Doublons et clés métier

## 1. Deux notions différentes

Un doublon exact répète toutes les colonnes. Un doublon métier répète une clé qui devrait être unique. Deux achats identiques d'un client peuvent en revanche être deux événements légitimes.

| ID transaction | Client | Montant | Statut |
|---|---|---:|---|
| T01 | C01 | 20 | valide |
| T02 | C01 | 20 | autre achat valide |
| T02 | C01 | 20 | doublon exact |
| T03 | C02 | 40 | conflit à investiguer |
| T03 | C02 | 45 | conflit à investiguer |

<div class="dpe"><div class="lab"><div class="lab-top"><span>LAB · UNICITÉ</span><strong>Quel est le bon grain ?</strong></div><label for="duplicate-method">Traitement</label> <select id="duplicate-method"><option value="raw">Brut</option><option value="exact">Retirer les doublons exacts</option><option value="key">Isoler les clés conflictuelles après déduplication</option></select><div id="duplicate-metrics" class="metrics"></div><div class="table-scroll"><table><thead><tr><th>Transaction</th><th>Client</th><th>Montant</th><th>Diagnostic</th></tr></thead><tbody id="duplicate-rows"></tbody></table></div><p id="duplicate-comment" aria-live="polite"></p></div></div>

## 2. Python

```python
import pandas as pd
df = pd.DataFrame({
    "transaction": ["T01","T02","T02","T03","T03"],
    "client": ["C01","C01","C01","C02","C02"],
    "montant": [20,20,20,40,45]})
# Enlever les copies strictes, puis isoler les conflits
exact = df.drop_duplicates()
conflits = exact[exact.duplicated("transaction", keep=False)]
valide = exact[~exact["transaction"].isin(conflits["transaction"])]
print(len(df), len(exact), len(conflits), len(valide))
```

Résultat attendu : 5, 4, 2, 2. Le conflit n'est pas résolu : il est isolé en attendant la source de vérité.

## 3. SQL

```sql
SELECT transaction_id, COUNT(*) AS n
FROM transactions
GROUP BY transaction_id
HAVING COUNT(*) > 1;
```

Cette requête détecte les répétitions de clé ; elle ne décide pas quelle ligne est correcte.

## 4. Choisir la règle

Vérifier le grain (client, commande, ligne de commande, mesure horodatée), les clés composites et les versions. Utiliser une date de mise à jour seulement si la règle « version la plus récente » est documentée. Ne jamais choisir arbitrairement la première ligne.
