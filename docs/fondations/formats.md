# Formats, unités et cohérence

<div class="dpe">
<article class="chapter" id="formats" style="--accent:#76baff"><header class="chapter-head"><div class="eyebrow">CYCLE DATA · 05.4</div><h2>Normaliser les formats et les types</h2><p>Faire en sorte que des informations identiques soient représentées de manière cohérente.</p></header></article>

</div>

## 1. Normaliser sans perdre l'information

| Avant | Après | Règle |
|---|---|---|
| " Rennes " | "rennes" | Espaces / casse |
| "2026-12-01" | date typée | Format ISO explicite |
| "1,5" | 1.5 | Séparateur décimal connu |
| 1500 g | 1,5 kg | Conversion d'unité documentée |

```python
import pandas as pd
df = pd.DataFrame({"ville":[" Rennes ","RENNES","Laval"],
                   "date":["2026-12-01","date inconnue","2026-12-03"],
                   "masse_g":[1500,2000,500]})
# Travailler sur une copie et conserver les valeurs originales
clean = df.copy()
clean["ville"] = clean["ville"].str.strip().str.lower()
clean["date"] = pd.to_datetime(clean["date"], format="%Y-%m-%d", errors="coerce")
clean["masse_kg"] = clean["masse_g"]/1000
print(clean)
print("Dates invalides :", clean["date"].isna().sum())
```

Une date invalide devient NaT ; conserver l'information d'erreur et l'investiguer. Ne pas convertir silencieusement les formats ambigus.

## 2. Cohérence métier

Une date de fin doit être postérieure ou égale à la date de début ; une référence doit exister dans la table parent ; un montant doit respecter son unité et son type. Une quantité négative peut être légitime pour un retour.

## 3. Contrôles de sortie

Tester schéma, clés, nullité, bornes, cardinalité, volume de lignes et fraîcheur. Enregistrer les rejets et la version des règles. Exécuter le pipeline deux fois sur la même entrée pour vérifier la reproductibilité.

## Exemple(s) supplémentaire(s) avec sortie contrôlée

```python
# DPE_EXEC
import pandas as pd
df = pd.DataFrame({"ville": [" Rennes ", "rennes"], "montant": ["12,5", "inconnu"]})
# Normaliser sans modifier la signification métier.
df["ville"] = df["ville"].str.strip().str.lower()
# Convertir le texte numérique ; rendre visibles les échecs.
df["montant_num"] = pd.to_numeric(df["montant"].str.replace(",", ".", regex=False), errors="coerce")
print("Villes :", df["ville"].unique().tolist())
print("Premier montant :", df.loc[0,"montant_num"])
print("Conversions impossibles :", df["montant_num"].isna().sum())
```

<div class="dpe"><div class="codebox"><div class="consolehead">SORTIE ATTENDUE · VÉRIFIÉE PAR CI</div><pre>Villes : ['rennes']
Premier montant : 12.5
Conversions impossibles : 1</pre></div></div>
