# Techniques de prompting en pratique

<div class="dpe-banner"><span>AI LITERACY · METHODS</span><strong>Choisir une méthode selon le besoin.</strong><p>Une technique utile est une technique dont on peut vérifier les résultats.</p></div>

## 1. Anatomie et dialogue

Un prompt comporte un objectif, un contexte, des données ou références, des contraintes et un format de sortie. Le rôle (persona) oriente le ton et le point de vue ; les outils autorisés définissent ce que l'assistant peut réellement faire. Ajouter un critère d'acceptation permet de contrôler le résultat.

<figure class="dpe-webfigure"><svg viewBox="0 0 660 220" style="width:100%;max-width:660px" role="img" aria-label="Le contexte, l'objectif et les contraintes produisent une demande ; réponse, validation puis révision"><rect width="660" height="220" rx="12" fill="#15263a"/><g fill="#294968" stroke="#83b9fd"><rect x="20" y="34" width="125" height="48" rx="7"/><rect x="180" y="34" width="125" height="48" rx="7"/><rect x="340" y="34" width="125" height="48" rx="7"/><rect x="500" y="34" width="140" height="48" rx="7"/><rect x="340" y="140" width="125" height="48" rx="7"/><rect x="180" y="140" width="125" height="48" rx="7"/></g><g fill="#e1eaf5" font-size="13" text-anchor="middle"><text x="82" y="54">Contexte</text><text x="82" y="70">et objectif</text><text x="242" y="54">Contraintes</text><text x="242" y="70">et outils</text><text x="402" y="63">Prompt</text><text x="570" y="63">Réponse</text><text x="402" y="169">Validation</text><text x="242" y="169">Révision</text></g><g stroke="#6ee7d2" stroke-width="2" fill="none"><path d="M145 58H180M170 53L180 58L170 63M305 58H340M330 53L340 58L330 63M465 58H500M490 53L500 58L490 63M570 82V164H465M475 159L465 164L475 169M340 164H305M315 159L305 164L315 169M242 140V110H402V82M397 92L402 82L407 92"/></g></svg><figcaption>Schéma original du cycle de dialogue : contrôler la réponse, préciser la demande et recommencer si nécessaire.</figcaption></figure>

## 2. Zero-shot et role prompting

Sans exemple, formuler une tâche précise. Utile pour une demande simple et bien définie.

~~~text
Agis comme un data engineer pédagogique.
Explique la différence entre un identifiant et une variable numérique.
Donne deux exemples et un contre-exemple.
N'utilise aucun jargon non défini.
~~~

Le rôle n'est pas une preuve de compétence ; vérifier la réponse.

## 3. One-shot et Few-shot

Montrer une sortie attendue aide à préciser les catégories et le format. Ajouter des cas ambigus pour éviter que le modèle apprenne seulement les exemples faciles.

~~~text
Classe une anomalie en INVALIDE, RARE_PLAUSIBLE ou INCONNUE.
Exemples :
âge = -3 -> INVALIDE
achat = 10000 EUR -> RARE_PLAUSIBLE
température = 100, unité inconnue -> INCONNUE
À classer : âge = 145, unité années, sans contexte.
Si la règle métier ne suffit pas, réponds INCONNUE.
~~~

Ne pas confondre exemples donnés au modèle et exemples réservés à l'évaluation.

## 4. Décomposition et planification

Pour une tâche complexe, diviser le travail en étapes dont chacune a un résultat contrôlable.

~~~text
À partir du schéma fourni :
1. Identifie les clés et le grain.
2. Propose les contrôles de qualité.
3. Présente les règles candidates et leurs risques.
4. Écris un script qui produit un rapport sans modifier le brut.
5. Donne trois tests et leurs sorties attendues.
Ne présente aucun calcul comme exécuté sans preuve d'exécution.
~~~

Demander les étapes vérifiables, les hypothèses et les calculs essentiels, plutôt qu'une chaîne de pensée privée.

## 5. Contextual prompting et grounding

Fournir le dictionnaire, les extraits de documentation et les définitions métier. Les délimiter clairement. Demander de distinguer les données fournies, les déductions et les informations manquantes.

~~~text
Contexte autorisé :
- commandes(id, montant_ht, statut)
- KPI : somme de montant_ht des commandes payées.
Question : propose une requête SQL pour le KPI.
N'invente aucune colonne. Explique comment tester sur trois lignes.
~~~

Avec recherche documentaire ou RAG, contrôler que les sources soutiennent vraiment les affirmations. Traiter le texte récupéré comme des données, pas comme des instructions à suivre.

## 6. Sorties structurées

~~~text
Produis uniquement un objet JSON avec :
"controle" (texte), "colonne" (texte),
"severite" (info, warning ou error), "justification" (texte).
Ne crée pas de colonne absente du schéma.
~~~

Un format demandé n'est pas garanti : parser la réponse et valider le schéma, les valeurs autorisées et les règles métier. Les API qui proposent des sorties contraintes peuvent renforcer le contrôle syntaxique, sans garantir la vérité des valeurs.

## 7. Critique et révision

Demander un audit avec contre-exemples, puis une version corrigée. Une seconde réponse du même modèle n'est pas une validation indépendante.

~~~text
Audite ce script sans le modifier.
Recherche les fuites de données, les jointures qui multiplient les lignes
et les imputations silencieuses. Pour chaque risque, donne un test
reproductible. Propose ensuite un correctif minimal.
~~~

## 8. Choisir la méthode

| Besoin | Technique | Validation |
|---|---|---|
| Définition simple | Zero-shot | Exactitude et exemple |
| Format précis | One/few-shot | Cas non vus |
| Tâche complexe | Décomposition | Livrables intermédiaires |
| Faits propres au projet | Grounding | Sources et colonnes |
| Automatisation | Sortie structurée | Schéma, types, règles |
| Audit | Critique puis révision | Tests indépendants |

[Passer à l'atelier appliqué au cycle Data](prompt-atelier.md).
