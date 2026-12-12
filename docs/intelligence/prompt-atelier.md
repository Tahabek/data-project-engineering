# Atelier · L'IA comme copilote Data

## 1. Préparer une demande exploitable

Choisir un assistant autorisé par votre organisation (ChatGPT, Claude, Gemini, Mistral ou autre). Fournir un schéma anonymisé et un petit échantillon synthétique plutôt que les fichiers confidentiels. L'assistant n'a pas nécessairement accès à Python, au web ou aux fichiers : vérifier les capacités effectives.

## 2. Cadrage et exploration

~~~text
Persona : data analyst pédagogique.
Objectif : définir des KPI utiles à une décision métier.
Contexte : [question métier et dictionnaire anonymisé].
Outils : aucun accès externe requis.
Contraintes : n'invente pas de définition métier.
Sortie : KPI, formule, grain, dénominateur, limites.
Validation : signale les KPI impossibles avec les données fournies.
~~~

## 3. Nettoyage des données

~~~text
Persona : data engineer.
Objectif : diagnostiquer les valeurs manquantes, doublons et anomalies.
Contexte : [schéma, statistiques et échantillon synthétique].
Outils : pandas ou SQL, si disponibles.
Contraintes : ne confonds pas zéro et absence ; ne supprime pas le brut.
Sortie : diagnostic, options de traitement, code et tests.
Validation : comparer effectifs, distributions et KPI avant/après.
~~~

Relier la réponse au chapitre [Valeurs manquantes](../fondations/manquantes.md). Demander pourquoi une médiane serait préférable à une moyenne, puis vérifier sur la distribution.

## 4. Visualisation et interprétation

~~~text
Propose trois graphiques répondant à [question métier].
Pour chacun : variables, axe, agrégation, unité, interprétation possible
et risque de mauvaise lecture. N'invente aucun résultat chiffré.
~~~

## 5. Machine Learning (si pertinent)

~~~text
À partir de [cible, grain et horizon temporel], propose une baseline,
une stratégie de séparation train/test, des métriques et les risques de fuite.
N'utilise que les informations disponibles au moment de la prédiction.
Donne un protocole, pas un score inventé.
~~~

## 6. Exercice : comparer deux prompts

Comparer « Nettoie mes données » avec le prompt structuré de la section 3. Utiliser uniquement des données fictives et le même assistant. Répéter si possible avec plusieurs entrées.

| Critère | 0 point | 1 point | 2 points |
|---|---|---|---|
| Exactitude | Erreurs majeures | Partiellement correct | Vérifié |
| Respect du schéma | Colonnes inventées | Hypothèses mal signalées | Aucun ajout injustifié |
| Justification | Aucune | Incomplète | Choix et limites clairs |
| Reproductibilité | Aucun test | Tests incomplets | Tests exécutables |
| Confidentialité | Risque ignoré | Précautions partielles | Données et droits respectés |

Le score sur 10 est une grille pédagogique locale, pas une garantie de qualité générale.

??? question "L'assistant annonce 12 % de valeurs manquantes sans avoir reçu de données ni exécuté de code. Que faire ?"
    Ne pas reprendre le chiffre. Demander le calcul ou le code, l'exécuter sur un environnement autorisé et comparer le résultat. Séparer exemples fictifs et résultats observés.

## 7. Protocole avant utilisation en production

Conserver la version du prompt, les cas de test, les versions du modèle et des outils quand disponibles, les résultats et les échecs. Prévoir une validation humaine avant toute action irréversible. Réévaluer si les données, le modèle ou le prompt changent.

[Retour au chapitre Prompt Engineering](prompt.md).
