# Cadrer le problème métier

<div class="dpe">
<article class="chapter" id="cadrage" style="--accent:#76baff"><header class="chapter-head"><div class="eyebrow">CYCLE DATA · 01</div><h2>Cadrer le problème métier</h2><p>Une bonne question avant un bon algorithme.</p></header></article>
<figure class="visual"><svg viewBox="0 0 760 180" role="img" aria-label="Du besoin au résultat" xmlns="http://www.w3.org/2000/svg"><title>Du besoin au résultat</title><text x="25" y="34" font-size="18" fill="#eaf4ff" text-anchor="start" font-weight="700">Du besoin au résultat</text><rect x="25.0" y="65" width="159.5" height="82" rx="12" fill="#76baff" fill-opacity=".09" stroke="#76baff"/><text x="104.75" y="96" font-size="16" fill="#76baff" text-anchor="middle" font-weight="700">Besoin</text><text x="104.75" y="119" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">Quel problème ?</text><path d="M188.5 106 L204.5 106" stroke="#87a0be" stroke-width="2" fill="none"/><circle cx="204.5" cy="106" r="3" fill="#87a0be"/><rect x="208.5" y="65" width="159.5" height="82" rx="12" fill="#6ee7d2" fill-opacity=".09" stroke="#6ee7d2"/><text x="288.25" y="96" font-size="16" fill="#6ee7d2" text-anchor="middle" font-weight="700">Question</text><text x="288.25" y="119" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">Que mesurer ?</text><path d="M372.0 106 L388.0 106" stroke="#87a0be" stroke-width="2" fill="none"/><circle cx="388.0" cy="106" r="3" fill="#87a0be"/><rect x="392.0" y="65" width="159.5" height="82" rx="12" fill="#c0a5ff" fill-opacity=".09" stroke="#c0a5ff"/><text x="471.75" y="96" font-size="16" fill="#c0a5ff" text-anchor="middle" font-weight="700">Indicateur</text><text x="471.75" y="119" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">Quelle unité ?</text><path d="M555.5 106 L571.5 106" stroke="#87a0be" stroke-width="2" fill="none"/><circle cx="571.5" cy="106" r="3" fill="#87a0be"/><rect x="575.5" y="65" width="159.5" height="82" rx="12" fill="#f5c27b" fill-opacity=".09" stroke="#f5c27b"/><text x="655.25" y="96" font-size="16" fill="#f5c27b" text-anchor="middle" font-weight="700">Décision</text><text x="655.25" y="119" font-size="12" fill="#dce8f8" text-anchor="middle" font-weight="500">Quelle action ?</text></svg><figcaption>Le choix des outils vient après la formulation de la question.</figcaption></figure>
</div>

## 1. Pourquoi commencer ici ?

Un projet Data ne commence pas par un fichier CSV ou un dashboard. Il commence par une **décision à éclairer**. Le besoin métier est ce que l'utilisateur veut comprendre ou améliorer ; la question analytique traduit ce besoin en quelque chose de mesurable.

| Besoin trop large | Question mesurable | Décision possible |
|---|---|---|
| Étudier la santé | Quel est le délai médian de prise en charge par service ? | Ajuster l'organisation |
| Comprendre les ventes | Quelle catégorie perd de la marge sur le dernier trimestre ? | Examiner prix et coûts |
| Analyser les transports | Quels créneaux présentent le plus de retards ? | Adapter la planification |

Ces trois exemples sont indépendants ; gardez votre sujet actuel.

## 2. Définir les cinq éléments du cadrage

1. **Utilisateur** : qui va lire et exploiter le résultat ?
2. **Périmètre** : population, période, zone géographique, exclusions.
3. **Question** : quelle comparaison ou estimation doit être faite ?
4. **Indicateurs** : unité, formule, fréquence et source.
5. **Critère de réussite** : comment saura-t-on que le résultat est utile et fiable ?

## 3. Passer d'une question à un KPI

Un taux est un rapport avec un dénominateur explicite. Par exemple, 24 événements en retard sur 120 événements éligibles donnent 20 %. Il ne faut pas diviser par un ensemble différent selon les périodes.


```python
# DPE_EXEC
# Calculer un indicateur sur une population définie.
retards = 24
evenements = 120
taux = 100 * retards / evenements
print(f"Taux de retard : {taux:.1f} %")
```

<div class="dpe"><div class="codebox"><div class="consolehead">SORTIE ATTENDUE · VÉRIFIÉE PAR CI</div><pre>Taux de retard : 20.0 %</pre></div></div>


!!! warning "Piège fréquent"
    Un indicateur sans période ni population ne permet pas de comparer deux résultats. Ne choisissez pas de modèle avant d'avoir défini la question.


## 4. À vérifier sur votre projet

- Votre problématique tient-elle en une phrase ?
- Les données disponibles couvrent-elles le périmètre ?
- Votre utilisateur saurait-il quoi faire avec le résultat ?

!!! success "Livrable"
    Une fiche de cadrage avec objectif, utilisateurs, sources, KPI, critères de réussite, contraintes et responsabilités.

## Approfondir la valeur métier

[Étude de marché](../business/marche.md) · [Customer Discovery](../business/validation.md) · [Business Model](../business/canvas.md). Pour un projet interne, adapter les méthodes au bénéfice opérationnel plutôt qu'au revenu.
