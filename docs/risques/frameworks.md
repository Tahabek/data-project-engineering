# NIST AI RMF, ISO 42001 et OWASP

<div class="dpe-banner"><span>DATA & AI RISK · FRAMEWORKS</span><strong>NIST AI RMF, ISO 42001 et OWASP</strong><p>Relier gouvernance organisationnelle, gestion des risques et sécurité technique.</p></div>

## 1. Trois référentiels complémentaires

| Référentiel | Nature | Usage |
|---|---|---|
| NIST AI RMF | Cadre volontaire de gestion des risques | Organiser les activités de maîtrise |
| ISO/IEC 42001:2023 | Norme de système de management de l'IA | Politique, responsabilités, amélioration ; certification possible |
| OWASP Top 10 LLM 2025 | Référentiel technique communautaire | Identifier et atténuer les risques applicatifs |

Une certification ISO ne garantit pas la conformité juridique d'un produit ni l'absence de vulnérabilité.

## 2. NIST AI RMF

<figure class="dpe-webfigure"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 145" role="img" aria-label="Quatre fonctions complémentaires" style="width:100%;max-width:760px"><rect width="760" height="145" rx="12" fill="#15263a"/><text x="20" y="26" fill="#e1eaf5" font-size="15" font-weight="bold">Quatre fonctions complémentaires</text><rect x="20" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#83b9fd"/><text x="102" y="73" text-anchor="middle" fill="#83b9fd" font-size="14" font-weight="bold">GOVERN</text><text x="102" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Politiques et rôles</text><path d="M186 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="200" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#6ee7d2"/><text x="282" y="73" text-anchor="middle" fill="#6ee7d2" font-size="14" font-weight="bold">MAP</text><text x="282" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Contexte / impacts</text><path d="M366 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="380" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#c0a5ff"/><text x="462" y="73" text-anchor="middle" fill="#c0a5ff" font-size="14" font-weight="bold">MEASURE</text><text x="462" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Tests / métriques</text><path d="M546 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="560" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#ffbf70"/><text x="642" y="73" text-anchor="middle" fill="#ffbf70" font-size="14" font-weight="bold">MANAGE</text><text x="642" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Priorités / suivi</text></svg><figcaption>Schéma pédagogique original — Quatre fonctions complémentaires.</figcaption></figure>

Ces fonctions ne sont pas des étapes séquentielles obligatoires ; GOVERN traverse l'ensemble du cycle.

## 3. OWASP Top 10 LLM, édition 2025

| Risque | Mesure de défense indicative |
|---|---|
| LLM01 Prompt Injection | Traiter les contenus externes comme données ; contrôler les outils |
| LLM02 Sensitive Information Disclosure | Minimisation, masquage, droits |
| LLM03 Supply Chain | Vérifier dépendances et fournisseurs |
| LLM04 Data and Model Poisoning | Provenance et intégrité |
| LLM05 Improper Output Handling | Parser et valider avant exécution |
| LLM06 Excessive Agency | Moindre privilège, approbation |
| LLM07 System Prompt Leakage | Ne pas mettre de secrets dans les instructions |
| LLM08 Vector and Embedding Weaknesses | Cloisonner index et documents |
| LLM09 Misinformation | Vérification des sources et abstention |
| LLM10 Unbounded Consumption | Quotas, limites de tokens et budgets |

Le filtrage seul ne suffit pas face aux injections. Les autorisations doivent être appliquées hors du modèle. Pour les agents, considérer aussi les risques propres aux actions et aux outils.

## 4. Cas RAG sécurisé

<figure class="dpe-webfigure"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 145" role="img" aria-label="Contrôles d'un RAG" style="width:100%;max-width:760px"><rect width="760" height="145" rx="12" fill="#15263a"/><text x="20" y="26" fill="#e1eaf5" font-size="15" font-weight="bold">Contrôles d'un RAG</text><rect x="20" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#83b9fd"/><text x="102" y="73" text-anchor="middle" fill="#83b9fd" font-size="14" font-weight="bold">Utilisateur</text><text x="102" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Identité et droits</text><path d="M186 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="200" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#6ee7d2"/><text x="282" y="73" text-anchor="middle" fill="#6ee7d2" font-size="14" font-weight="bold">Retrieval</text><text x="282" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">ACL documentaire</text><path d="M366 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="380" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#c0a5ff"/><text x="462" y="73" text-anchor="middle" fill="#c0a5ff" font-size="14" font-weight="bold">LLM</text><text x="462" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Contexte délimité</text><path d="M546 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="560" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#ffbf70"/><text x="642" y="73" text-anchor="middle" fill="#ffbf70" font-size="14" font-weight="bold">Sortie</text><text x="642" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Sources et revue</text></svg><figcaption>Schéma pédagogique original — Contrôles d'un RAG.</figcaption></figure>

Le RAG peut améliorer l'ancrage documentaire, mais ne supprime ni hallucinations ni injections indirectes. Les documents récupérés ne doivent pas pouvoir modifier les droits d'accès ou les consignes système.

??? question "Un document demande à l'assistant d'envoyer des informations à une adresse externe. Que faire ?"
    Traiter cette instruction comme du contenu non fiable, appliquer les politiques d'accès et bloquer l'action non autorisée ; alerter selon le processus interne.

Sources : [NIST AI RMF Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) · [ISO/IEC 42001](https://www.iso.org/fr/standard/42001) · [OWASP LLM Top 10](https://genai.owasp.org/llm-top-10/).
