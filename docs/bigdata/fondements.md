# Big Data et calcul distribué

<div class="dpe-banner"><span>BIG DATA · FOUNDATIONS</span><strong>Big Data et calcul distribué</strong><p>Comprendre pourquoi distribuer, et quand ne pas le faire.</p></div>

## 1. Les V du Big Data

Volume, vélocité, variété, véracité et valeur : ces dimensions aident à diagnostiquer les besoins. Aucun nombre de gigaoctets universel ne définit Big Data. Mesurer mémoire, durée, coûts et croissance avant de distribuer.

## 2. Hadoop et MapReduce

HDFS distribue les blocs de fichiers ; YARN gère les ressources de calcul ; MapReduce découpe le calcul en map, shuffle et reduce. Exemple : compter les mots d'un corpus.

<figure class="dpe-webfigure"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 145" role="img" aria-label="Word count distribué" style="width:100%;max-width:760px"><rect width="760" height="145" rx="12" fill="#15263a"/><text x="20" y="26" fill="#e1eaf5" font-size="15" font-weight="bold">Word count distribué</text><rect x="20" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#83b9fd"/><text x="102" y="73" text-anchor="middle" fill="#83b9fd" font-size="14" font-weight="bold">Partition</text><text x="102" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Fichiers A/B</text><path d="M186 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="200" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#6ee7d2"/><text x="282" y="73" text-anchor="middle" fill="#6ee7d2" font-size="14" font-weight="bold">Map</text><text x="282" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">mot → 1</text><path d="M366 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="380" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#c0a5ff"/><text x="462" y="73" text-anchor="middle" fill="#c0a5ff" font-size="14" font-weight="bold">Shuffle</text><text x="462" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Grouper par mot</text><path d="M546 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="560" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#ffbf70"/><text x="642" y="73" text-anchor="middle" fill="#ffbf70" font-size="14" font-weight="bold">Reduce</text><text x="642" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Sommer</text></svg><figcaption>Schéma pédagogique original — Word count distribué.</figcaption></figure>

Corpus A : « data ia data », corpus B : « ia data ». Map produit des paires (mot, 1). Shuffle regroupe par clé ; reduce calcule data=3 et ia=2. Les transferts réseau et les clés déséquilibrées peuvent coûter cher.

## 3. Partitionnement et réplication

Partitionner répartit les données ; répliquer crée des copies pour disponibilité ou tolérance aux pannes. Trop de petites partitions accroît les métadonnées et le coût de planification ; trop peu limite le parallélisme. Un hot key crée du skew.

## 4. Scale-up et scale-out

Augmenter CPU/RAM d'une machine est simple jusqu'à une limite. Ajouter des machines permet le parallélisme mais introduit réseau, coordination et pannes partielles.

??? question "Un fichier de 50 Mo est traité en 2 secondes localement. Faut-il un cluster ?"
    Non sans exigence supplémentaire : mesurer le besoin réel avant d'ajouter la complexité.

Documentation : [Apache Hadoop](https://hadoop.apache.org/docs/current/).
