# Détecter et traiter les doublons

<div class="dpe">
<article class="chapter" id="doublons" style="--accent:#76baff"><header class="chapter-head"><div class="eyebrow">CYCLE DATA · 05.2</div><h2>Détecter et traiter les doublons</h2><p>Un doublon exact et un conflit d'identifiant ne se traitent pas pareil.</p></header></article>

</div>

## 1. Définir ce qu'est une ligne

Si une ligne représente une commande, deux achats d'un même client ne sont pas des doublons. Si une ligne représente un client unique, le même identifiant deux fois doit être étudié.

<div class="dpe"><div class="table-scroll"><table><thead><tr><th>id</th><th>client</th><th>montant</th><th>diagnostic</th></tr></thead><tbody><tr><td>101</td><td>A</td><td>20</td><td>Original</td></tr><tr class="badrow"><td>101</td><td>A</td><td>20</td><td>Copie exacte</td></tr><tr><td>102</td><td>A</td><td>35</td><td>Autre commande légitime</td></tr><tr class="checkrow"><td>103</td><td>B</td><td>50</td><td>Conflit à examiner</td></tr><tr class="checkrow"><td>103</td><td>B</td><td>55</td><td>Conflit à examiner</td></tr></tbody></table></div></div>

## 2. Observer avant/après

<div class="dpe"><div class="lab" id="duplicate-lab"><div class="lab-top"><span>EXPÉRIENCE INTERACTIVE</span><strong>Dédupliquer sans perdre d'information</strong></div><p>Comparez la suppression exacte et une suppression aveugle sur l'identifiant.</p><label>Traitement <select id="duplicate-method"><option value="none">Aucun</option><option value="exact">Doublons exacts</option><option value="key">Garder le premier ID (démonstration risquée)</option></select></label><div id="duplicate-metrics" class="metrics"></div><div class="table-scroll"><table><thead><tr><th>ID</th><th>Client</th><th>Montant</th><th>Statut</th></tr></thead><tbody id="duplicate-rows"></tbody></table></div><p id="duplicate-message" aria-live="polite"></p></div></div>

## 3. Détection avec Pandas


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


## 4. Résoudre les conflits

Pour un même identifiant avec deux valeurs, examiner la source, la date de mise à jour et la règle métier. Si la règle dit explicitement de conserver l'état le plus récent, trier par horodatage puis sélectionner le dernier. Sinon, mettre en quarantaine et demander validation. Ne jamais choisir arbitrairement la première ligne.

!!! success "Contrôle après traitement"
    Vérifier l'unicité sur la clé prévue, le nombre de lignes écartées et les totaux métier recalculés.

