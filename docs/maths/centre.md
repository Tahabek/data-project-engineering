# Moyenne, médiane et mode

## 1. Moyenne arithmétique

La moyenne répartit uniformément la somme des valeurs entre les observations : \(\bar{x}=\frac{1}{n}\sum_{i=1}^{n} x_i\).

Exemple : les durées 10, 12, 14, 16, 18 minutes donnent une somme de 70 et une moyenne de 14 minutes. Elle est utile lorsque les valeurs sont assez symétriques et comparables, ou lorsque le total par observation est important.

## 2. Médiane

Trier les valeurs. Pour un effectif impair, prendre la valeur centrale ; pour un effectif pair, prendre la moyenne des deux centrales.

- 10, 12, 14, 16, 18 → médiane 14.
- 10, 12, 14, 16 → médiane 13.

La médiane résiste mieux aux valeurs extrêmes. Elle indique le centre de la distribution, sans représenter le total.

## 3. Comparaison interactive

<div class="dpe"><div class="lab"><div class="lab-top"><span>LAB · STATISTIQUES</span><strong>Une valeur extrême change-t-elle tout ?</strong></div><p>Les quatre premières durées restent fixes. Modifiez la dernière observation.</p><label for="centre-slider">Dernière durée : <output id="centre-value">18</output> min</label><input id="centre-slider" type="range" min="18" max="200" value="18" step="1" style="width:100%"><div id="centre-metrics" class="metrics"></div><div id="centre-chart" class="dynamic-chart"></div><p id="centre-comment" aria-live="polite"></p></div></div>

Avec 10, 12, 14, 16, 100, la moyenne monte à 30,4, mais la médiane reste à 14. La valeur 100 peut être réelle : elle ne doit pas être supprimée automatiquement.

## 4. Quand choisir quoi ?

| Besoin | Indicateur | Pourquoi |
|---|---|---|
| Coût moyen par dossier | Moyenne | La somme des coûts compte |
| Salaire typique | Médiane | Les très hauts salaires tirent la moyenne |
| Durée très asymétrique | Médiane + quartiles | Rend visibles centre et dispersion |
| Catégorie la plus fréquente | Mode | Applicable aux catégories |
| Comparer des moyennes de groupes | Moyenne pondérée | Tenir compte des effectifs |

Pour 10 mesures de moyenne 20 et 90 de moyenne 40 : moyenne globale = (10 × 20 + 90 × 40) / 100 = 38, et non 30.

## 5. Python

```python
from statistics import mean, median, multimode

# Mesures indépendantes, exemple fictif
x = [10, 12, 14, 16, 100]
print(mean(x), median(x))
print(multimode(["A", "B", "A", "C"]))
```

Résultat attendu : 30.4, 14, puis ['A'].

!!! question "À vérifier dans votre projet"
    La moyenne et la médiane sont-elles très différentes ? Si oui, visualisez la distribution avant de choisir.

## 6. Calculer et interpréter, pas seulement appliquer une formule

### 6.1 Exemple : salaires mensuels fictifs

| Employé | A | B | C | D | E |
|---|---:|---:|---:|---:|---:|
| Salaire (€) | 1800 | 1900 | 2000 | 2100 | 10200 |

\[
\bar x=\frac{1800+1900+2000+2100+10200}{5}=3600
\]

La médiane vaut 2 000 €. Quatre personnes sur cinq gagnent moins de 3 600 €. La moyenne est pourtant correcte : elle donne la masse salariale divisée par cinq. Pour décrire le salaire typique, choisir la médiane ; pour budgéter la masse salariale, utiliser la moyenne et l'effectif.

### 6.2 Effet d'une distribution asymétrique

<figure class="dpe-webfigure">
<svg viewBox="0 0 640 230" role="img" aria-label="Distribution des cinq salaires, médiane 2000 euros et moyenne 3600 euros" style="width:100%;max-width:640px">
<rect x="1" y="1" width="638" height="228" rx="12" fill="#15263a"/>
<g stroke="#8296ad" stroke-width="1"><path d="M50 165H600"/><path d="M50 160V170M160 160V170M270 160V170M380 160V170M490 160V170M600 160V170"/></g>
<g fill="#e1eaf5" font-size="12" text-anchor="middle"><text x="50" y="190">0 €</text><text x="160" y="190">2 200</text><text x="270" y="190">4 400</text><text x="380" y="190">6 600</text><text x="490" y="190">8 800</text><text x="600" y="190">11 000</text></g>
<g fill="#83b9fd"><circle cx="140" cy="145" r="5"/><circle cx="145" cy="128" r="5"/><circle cx="150" cy="111" r="5"/><circle cx="155" cy="94" r="5"/><circle cx="560" cy="145" r="6"/></g>
<path d="M150 80V165" stroke="#6ee7d2" stroke-width="2" stroke-dasharray="4 4"/><path d="M230 80V165" stroke="#ffbf70" stroke-width="2" stroke-dasharray="4 4"/>
<g font-size="13" font-weight="bold"><text x="72" y="43" fill="#6ee7d2">Médiane : 2 000 €</text><text x="237" y="65" fill="#ffbf70">Moyenne : 3 600 €</text><text x="505" y="125" fill="#e1eaf5">10 200 €</text></g>
</svg>
<figcaption>Figure originale : chaque point est un employé. Les hauteurs servent uniquement à séparer les points proches ; l'axe horizontal représente les salaires.</figcaption>
</figure>

### 6.3 Moyenne pondérée : ne pas moyenner des moyennes à l'aveugle

Un site traite 20 dossiers avec un délai moyen de 5 min, un autre 80 dossiers avec un délai de 15 min. Le délai global vaut (20 × 5 + 80 × 15) / 100 = 13 min. La moyenne simple des deux sites (10 min) répond à une autre question : le délai moyen d'un site choisi uniformément.

!!! tip "Règle de décision"
    Commencer par visualiser la distribution ; comparer moyenne, médiane et quartiles. Une grande différence entre moyenne et médiane invite à examiner la forme de la distribution, pas à supprimer des observations.

## 7. S'entraîner

??? question "Exercice 1 — 3, 5, 6, 8, 28 : quelle mesure pour une durée typique ?"
    Somme = 50 ; moyenne = 10 ; médiane = 6. La médiane décrit mieux le centre de ces observations asymétriques. La moyenne reste pertinente pour estimer un temps total.

??? question "Exercice 2 — 8 clients sur 10 sont satisfaits à A, 45 sur 90 à B. Taux global ?"
    53 / 100 = 53 %. La moyenne non pondérée de 80 % et 50 % donne 65 %, ce qui n'est pas le taux global par client.
