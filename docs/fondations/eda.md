# Explorer les données (EDA)

<div class="dpe">
<article class="chapter" id="eda" style="--accent:#76baff"><header class="chapter-head"><div class="eyebrow">CYCLE DATA · 04</div><h2>Explorer les données (EDA)</h2><p>Observer avant de nettoyer ou de conclure.</p></header></article>
<figure class="visual"><svg viewBox="0 0 760 250" role="img" aria-label="Histogramme et dispersion" xmlns="http://www.w3.org/2000/svg"><title>Histogramme et dispersion</title><text x="25" y="32" font-size="18" fill="#eaf4ff" text-anchor="start" font-weight="700">Distribution</text><text x="415" y="32" font-size="18" fill="#eaf4ff" text-anchor="start" font-weight="700">Relation entre deux variables</text><rect x="50" y="168" width="38" height="22" fill="#76baff" rx="3"/><text x="69" y="211" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">1</text><rect x="94" y="135" width="38" height="55" fill="#76baff" rx="3"/><text x="113" y="211" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">2</text><rect x="138" y="69" width="38" height="121" fill="#76baff" rx="3"/><text x="157" y="211" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">3</text><rect x="182" y="102" width="38" height="88" fill="#76baff" rx="3"/><text x="201" y="211" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">4</text><rect x="226" y="146" width="38" height="44" fill="#76baff" rx="3"/><text x="245" y="211" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">5</text><rect x="270" y="179" width="38" height="11" fill="#76baff" rx="3"/><text x="289" y="211" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">6</text><path d="M40 60V190H335 M410 60V190H720" stroke="#8aa2bc" fill="none"/><circle cx="430" cy="171" r="5" fill="#6ee7d2"/><circle cx="454" cy="158" r="5" fill="#6ee7d2"/><circle cx="480" cy="167" r="5" fill="#6ee7d2"/><circle cx="510" cy="132" r="5" fill="#6ee7d2"/><circle cx="538" cy="143" r="5" fill="#6ee7d2"/><circle cx="565" cy="108" r="5" fill="#6ee7d2"/><circle cx="591" cy="118" r="5" fill="#6ee7d2"/><circle cx="620" cy="91" r="5" fill="#6ee7d2"/><circle cx="650" cy="78" r="5" fill="#6ee7d2"/><circle cx="690" cy="63" r="5" fill="#6ee7d2"/><text x="185" y="235" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">Classes de valeurs</text><text x="565" y="235" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">Variable X</text></svg><figcaption>Illustrations fictives : l’histogramme décrit une distribution ; le nuage de points aide à examiner une relation.</figcaption></figure>
</div>

## 1. Faire l'état des lieux

L'exploration (Exploratory Data Analysis) répond à quatre questions : combien de données, quels types, quelles distributions et quelles anomalies ? Elle permet de formuler des hypothèses et de détecter les difficultés avant de transformer le dataset.


```python
# DPE_EXEC
import pandas as pd

# Mesures fictives : une valeur manquante et une valeur extrême.
df = pd.DataFrame({"mesure": [10, 12, 14, 14, 50, None]})
s = df["mesure"]
print("Lignes :", len(s))
print("Manquantes :", s.isna().sum())
print(f"Moyenne : {s.mean():.1f}")
print(f"Médiane : {s.median():.1f}")
print("Min / max :", int(s.min()), int(s.max()))
```

<div class="dpe"><div class="codebox"><div class="consolehead">SORTIE ATTENDUE · VÉRIFIÉE PAR CI</div><pre>Lignes : 6
Manquantes : 1
Moyenne : 20.0
Médiane : 14.0
Min / max : 10 50</pre></div></div>


La moyenne est plus élevée que la médiane parce qu'une valeur extrême tire la moyenne vers le haut. Ce n'est pas encore une preuve d'erreur.

## 2. Choisir le graphique en fonction de la question

| Graphique | À quoi sert-il ? | Attention |
|---|---|---|
| Histogramme | répartition d'une variable numérique | nombre et largeur des classes |
| Boxplot | médiane, quartiles et valeurs atypiques | un point hors moustaches n'est pas forcément faux |
| Barres | comparaison de catégories | échelle et dénominateur |
| Nuage de points | relation entre deux variables | corrélation ≠ causalité |
| Courbe | évolution chronologique | périodes absentes, agrégation |

<div class="dpe"><div class="lab" id="eda-lab"><div class="lab-top"><span>EXPÉRIENCE INTERACTIVE</span><strong>Observer une distribution</strong></div><p>Déplacez la valeur extrême. Les mesures de tendance centrale sont recalculées sur les mêmes données.</p><label>Valeur extrême : <output id="eda-value">50</output><input id="eda-slider" type="range" min="14" max="100" value="50" step="1"></label><div class="metrics" id="eda-metrics"></div><div class="dynamic-chart" id="eda-chart"></div></div></div>

## 3. Chercher des relations et anomalies

Comparer les distributions par catégorie, examiner les tendances temporelles et la fréquence des données manquantes. Une corrélation de Pearson élevée indique une association linéaire, pas une preuve de cause. Une relation non linéaire peut avoir une corrélation proche de zéro.

## 4. Transformer les observations en actions

Établissez une liste : « variable date mal typée », « doublons suspects », « catégorie inconnue », « valeur extrême à vérifier ». Associez chaque anomalie à une règle et à un traitement à documenter.

!!! success "Livrable"
    Notebook d'EDA avec statistiques, graphiques commentés, hypothèses et liste des problèmes de qualité.


## Pourquoi toujours visualiser ?

<figure class="dpe-webfigure"><a href="https://commons.wikimedia.org/wiki/File:Julia-anscombe-plot-1.png"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/Julia-anscombe-plot-1.png" alt="Quartet d'Anscombe : quatre nuages aux statistiques descriptives très proches mais aux structures différentes" loading="lazy" referrerpolicy="no-referrer"></a><figcaption>Quartet d'Anscombe : quatre nuages aux statistiques descriptives très proches mais aux structures différentes — Cormullion, Wikimedia Commons, CC BY-SA 4.0. <a href="https://commons.wikimedia.org/wiki/File:Julia-anscombe-plot-1.png">Source et licence</a>. Figure non modifiée.</figcaption></figure>

La moyenne et la corrélation ne suffisent pas à caractériser une distribution. Dans ces quatre jeux construits, la relation apparente peut être linéaire, courbe ou dominée par une observation. L'EDA permet de détecter ce que les résumés numériques masquent.
