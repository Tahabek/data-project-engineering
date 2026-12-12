# Normaliser les formats et les types

<div class="dpe">
<article class="chapter" id="formats" style="--accent:#76baff"><header class="chapter-head"><div class="eyebrow">CYCLE DATA · 05.4</div><h2>Normaliser les formats et les types</h2><p>Faire en sorte que des informations identiques soient représentées de manière cohérente.</p></header></article>

</div>

## 1. Les erreurs de représentation

| Avant | Après | Pourquoi |
|---|---|---|
| " Rennes " / "rennes" | "rennes" | catégorie unique |
| "12,5" | 12.5 | nombre décimal |
| "31/12/2026" | 2026-12-31 | date interprétable |
| 180 cm / 1,80 m | 1.80 m | unité commune |

Ne convertissez pas les identifiants en nombres si les zéros initiaux sont significatifs. Pour les dates ambiguës, imposer le format source.

## 2. Exemple de transformation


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


## 3. Contrôles de cohérence

Vérifiez les unités, les dates de début et de fin, les catégories autorisées, les clés obligatoires et les contraintes métier. Une conversion échouée doit être enregistrée, et non remplacée silencieusement.

!!! success "Livrable"
    Dictionnaire de données mis à jour avec types, unités, nomenclatures et règles de validation.

