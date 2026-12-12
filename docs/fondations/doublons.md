# Doublons et clés métier

<div class="dpe">
<article class="chapter" id="doublons" style="--accent:#76baff"><header class="chapter-head"><div class="eyebrow">CYCLE DATA · 05.2</div><h2>Détecter et traiter les doublons</h2><p>Un doublon exact et un conflit d'identifiant ne se traitent pas pareil.</p></header></article>

</div>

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

## Exemple(s) supplémentaire(s) avec sortie contrôlée

```python
# DPE_EXEC
import pandas as pd
df = pd.DataFrame({"id": [101,101,102,103,103], "client": ["A","A","A","B","B"], "montant": [20,20,35,50,55]})
print("Doublons exacts :", df.duplicated().sum())
clean = df.drop_duplicates()
# Marquer tous les enregistrements dont la clé est répétée.
conflits = clean[clean.duplicated(subset=["id"], keep=False)]
print("Lignes après déduplication exacte :", len(clean))
print("IDs en conflit :", sorted(conflits["id"].unique().tolist()))
```

<div class="dpe"><div class="codebox"><div class="consolehead">SORTIE ATTENDUE · VÉRIFIÉE PAR CI</div><pre>Doublons exacts : 1
Lignes après déduplication exacte : 4
IDs en conflit : [103]</pre></div></div>

## 5. Le piège des jointures

Une table de commandes contient un identifiant unique par commande. Une table d'articles contient plusieurs lignes par commande. Une jointure 1:N répète le montant total de la commande sur chaque article : le sommer après la jointure peut multiplier artificiellement le chiffre d'affaires.

~~~python
import pandas as pd
commandes = pd.DataFrame({"id": [1, 2], "total": [100, 50]})
articles = pd.DataFrame({"id": [1, 1, 2], "article": ["A", "B", "C"]})
joint = commandes.merge(articles, on="id", validate="one_to_many")
assert commandes.total.sum() == 150
assert joint.total.sum() == 250
~~~

Le total correct est 150, pas 250. Calculer le KPI au grain commande, ou agréger les articles au grain voulu avant de joindre. Vérifier la cardinalité attendue, les lignes non appariées et les totaux.

??? question "Deux lignes ont même client, même date et même montant, mais des identifiants de transaction différents. Les supprimer ?"
    Non sans preuve supplémentaire. Il peut s'agir de deux achats légitimes. La clé métier et la provenance déterminent le traitement.
