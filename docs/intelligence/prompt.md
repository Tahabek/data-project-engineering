# Prompt Engineering

<div class="dpe-banner"><span>AI LITERACY · APPLIED PROMPTING</span><strong>Demander, cadrer, vérifier.</strong><p>Utiliser ChatGPT, Claude, Gemini, Mistral ou un autre assistant pour comprendre et accélérer le travail, pas remplacer le jugement métier.</p></div>

## 1. Pourquoi le prompt compte

Un prompt est une instruction accompagnée des informations nécessaires à la tâche. Une question vague augmente les hypothèses que l'assistant doit faire. Un rôle seul (« tu es expert ») ne garantit ni expertise ni exactitude.

## 2. Anatomie d'un prompt

<div class="dpe-topic-grid" markdown="1">

- **Persona / rôle** — quel angle d'expertise adopter ?
- **Objectif** — quel résultat concret faut-il produire ?
- **Contexte** — données disponibles, public, périmètre et état du projet.
- **Outils** — Python/pandas, SQL, documentation, fichiers ou recherche si autorisés et disponibles.
- **Contraintes** — pas de donnée inventée, pas de suppression silencieuse, confidentialité.
- **Format** — tableau, code commenté, rapport, JSON ou checklist.
- **Validation** — hypothèses, tests, sources, limites et critères de réussite.

</div>

Un outil mentionné dans un prompt n'est pas automatiquement disponible. Si l'assistant ne peut pas exécuter le code, il doit le préciser.

## 3. Du vague au précis

**Vague :** « Nettoie mon dataset. »

**Structuré :**

```text
Rôle : agis comme un data engineer pédagogique.
Objectif : proposer un pipeline de nettoyage reproductible.
Contexte : tableau de mesures, colonnes id, date, valeur, site.
Outils : Python et pandas ; utilise uniquement le schéma fourni.
Contraintes : ne suppose pas que zéro signifie manquant ;
ne supprime pas les anomalies sans justification.
Format : tableau de diagnostic, code commenté, contrôles avant/après.
Validation : signale les hypothèses et propose des tests.
Si des informations sont absentes, indique-les.
```

## 4. Les principales méthodes

| Technique | Principe | Exemple adapté au Data |
|---|---|---|
| Zero-shot | Instruction sans exemple | Classer une liste de problèmes qualité |
| One-shot | Un exemple | Montrer une entrée et la sortie voulue |
| Few-shot | Plusieurs exemples représentatifs | Apprendre le format de classification d'incidents |
| Persona / role prompting | Fixer l'angle et le niveau | Auditer comme un data engineer |
| Contextual prompting | Fournir faits, dictionnaire et contraintes | Générer une requête à partir d'un schéma SQL |
| Decomposition | Diviser la tâche en livrables vérifiables | Profilage → diagnostic → proposition → tests |
| Structured output | Format imposé, validé par schéma si possible | JSON de contrôles qualité |
| Grounding | Réponse appuyée sur sources fournies | Citer colonnes et résultats calculés |
| Critique et révision | Faire relire puis corriger | Examiner un script et écrire les tests manquants |

Les modèles de raisonnement n'ont pas besoin de révéler leur chaîne de pensée privée. Demander plutôt une méthode vérifiable, les calculs essentiels, un résultat et ses limites.

## 5. Few-shot : exemple complet

```text
Classe les anomalies selon les catégories :
MANQUANTE, FORMAT, INVALIDE, A_VERIFIER.
Exemples :
"date absente" -> MANQUANTE
"2026/13/45" -> INVALIDE
" Rennes " -> FORMAT
"commande de 10000 EUR" -> A_VERIFIER
Maintenant classe "montant non renseigné".
Réponds uniquement avec une catégorie.
```

Sortie attendue : MANQUANTE. Un exemple n'est pas une garantie ; tester aussi les cas ambigus.

## 6. Atelier : construire son prompt

<div class="dpe"><div class="lab"><div class="lab-top"><span>LAB · PROMPT BUILDER</span><strong>Préparer une requête pour son propre projet</strong></div><div class="form-grid"><label>Persona<input id="pr-role" value="Data engineer pédagogique"></label><label>Objectif<input id="pr-goal" placeholder="Diagnostiquer les valeurs manquantes"></label><label class="wide">Contexte<textarea id="pr-context" placeholder="Schéma anonymisé et besoin métier"></textarea></label><label>Outils<input id="pr-tools" value="Python, pandas"></label><label>Contraintes<input id="pr-rules" value="Ne pas inventer ni supprimer sans justification"></label><label>Format<input id="pr-format" value="Diagnostic, code commenté, tests"></label><label>Validation<input id="pr-check" value="Vérifier les comptages avant/après"></label></div><button id="pr-build" type="button">Construire</button> <button id="pr-copy" type="button">Copier</button><pre id="pr-output" style="white-space:pre-wrap"></pre><p id="pr-status" aria-live="polite"></p></div></div>

Cet atelier ne contacte aucun service d'IA. Il prépare un prompt local que vous pouvez copier vers un assistant autorisé.

## 7. Utiliser l'IA avec rigueur

Anonymiser les données ; ne jamais transmettre de secrets, données personnelles non autorisées ou clés API. Demander une distinction entre faits et hypothèses. Exécuter le code dans un environnement isolé, relire les requêtes SQL, tester les sorties et vérifier les références. Ne pas présenter une suggestion générée comme un résultat réellement calculé.

### Documentation

- [OpenAI — Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OpenAI — Reasoning best practices](https://developers.openai.com/api/docs/guides/reasoning-best-practices)
- [Anthropic — Prompting best practices](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/prompt-templates-and-variables)

## 8. Aller plus loin

- [Techniques de prompting en pratique](prompt-techniques.md) : exemples complets, choix des méthodes et limites.
- [Atelier : copilote d'un projet Data](prompt-atelier.md) : prompts prêts à adapter à chaque étape, vérification des réponses et confidentialité.

Le prompt est une spécification testable, pas une formule magique. Un bon prompt ne garantit pas une bonne réponse ; c'est l'évaluation sur des cas représentatifs qui permet de conclure.
