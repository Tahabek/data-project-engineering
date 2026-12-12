# Formats, unités et cohérence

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
