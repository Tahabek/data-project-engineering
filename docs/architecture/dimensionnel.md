# Modélisation dimensionnelle · étoile et flocon

<div class="dpe-banner"><span>DATA ARCHITECTURE · MODELING</span><strong>Modélisation dimensionnelle · étoile et flocon</strong><p>Fixer le grain avant de produire un indicateur.</p></div>

## 1. Faits et dimensions

Une table de faits représente un événement ou une mesure à un grain précis, par exemple une ligne de commande. Les dimensions décrivent le contexte : date, produit, magasin. Une clé étrangère relie chaque fait à une dimension.

<figure class="dpe-webfigure"><svg viewBox="0 0 700 330" role="img" aria-label="Schéma en étoile, fait ventes relié aux dimensions date produit magasin" style="width:100%;max-width:700px"><rect width="700" height="330" rx="12" fill="#15263a"/><g stroke="#83b9fd" stroke-width="2"><path d="M350 98V135M205 198H270M430 198H495"/></g><g fill="#243b52" stroke="#6ee7d2"><rect x="270" y="30" width="160" height="68" rx="8"/><rect x="25" y="160" width="180" height="76" rx="8"/><rect x="495" y="160" width="180" height="76" rx="8"/></g><rect x="270" y="135" width="160" height="125" rx="8" fill="#35486b" stroke="#c0a5ff"/><g fill="#e1eaf5" text-anchor="middle" font-size="14"><text x="350" y="55">DIM_DATE</text><text x="350" y="78">date_id · mois</text><text x="115" y="185">DIM_PRODUIT</text><text x="115" y="209">produit_id · catégorie</text><text x="585" y="185">DIM_MAGASIN</text><text x="585" y="209">magasin_id · région</text><text x="350" y="160">FAIT_VENTE</text><text x="350" y="184">date_id · produit_id</text><text x="350" y="205">magasin_id</text><text x="350" y="226">quantité · montant</text></g></svg><figcaption>Schéma en étoile original : le fait porte les mesures et les clés de contexte.</figcaption></figure>

## 2. Étoile versus flocon

L'étoile privilégie des dimensions directement liées au fait. Le flocon normalise certaines dimensions (par exemple produit → catégorie), réduisant la redondance mais multipliant les jointures. Pour conserver l'historique d'une dimension, SCD type 2 stocke des versions avec dates de validité et clé substitut.

## 3. Exemple SQL

~~~sql
SELECT d.mois, p.categorie, SUM(f.montant) AS ca
FROM fait_vente f
JOIN dim_date d ON f.date_id = d.date_id
JOIN dim_produit p ON f.produit_id = p.produit_id
GROUP BY d.mois, p.categorie;
~~~

Une somme de chiffre d'affaires est additive si le grain et les jointures sont corrects ; un taux doit être recalculé à partir du numérateur et dénominateur, non additionné.

??? question "Une dimension produit contient deux lignes pour la même clé. Que risque la jointure ?"
    Elle peut dupliquer les faits et gonfler les totaux. Vérifier l'unicité de la clé ou sélectionner la version temporelle correcte.
