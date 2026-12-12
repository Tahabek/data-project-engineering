# Apache Spark et Apache Kafka

<div class="dpe-banner"><span>BIG DATA · DISTRIBUTED SYSTEMS</span><strong>Apache Spark et Apache Kafka</strong><p>Distinguer calcul distribué et transport d'événements.</p></div>

## 1. Spark : architecture

<figure class="dpe-webfigure"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 145" role="img" aria-label="Exécution Spark" style="width:100%;max-width:760px"><rect width="760" height="145" rx="12" fill="#15263a"/><text x="20" y="26" fill="#e1eaf5" font-size="15" font-weight="bold">Exécution Spark</text><rect x="20" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#83b9fd"/><text x="102" y="73" text-anchor="middle" fill="#83b9fd" font-size="14" font-weight="bold">Driver</text><text x="102" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Plan et coordination</text><path d="M186 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="200" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#6ee7d2"/><text x="282" y="73" text-anchor="middle" fill="#6ee7d2" font-size="14" font-weight="bold">Cluster</text><text x="282" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Ressources</text><path d="M366 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="380" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#c0a5ff"/><text x="462" y="73" text-anchor="middle" fill="#c0a5ff" font-size="14" font-weight="bold">Executors</text><text x="462" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Tâches parallèles</text><path d="M546 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="560" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#ffbf70"/><text x="642" y="73" text-anchor="middle" fill="#ffbf70" font-size="14" font-weight="bold">Résultat</text><text x="642" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Stockage / sortie</text></svg><figcaption>Schéma pédagogique original — Exécution Spark.</figcaption></figure>

Les transformations construisent généralement un plan paresseux ; les actions déclenchent un calcul. Le DAG représente les dépendances, les stages sont séparés notamment par des shuffles. Le cache est optionnel ; Spark peut écrire sur disque et ne garantit pas que tout tienne en mémoire.

~~~python
# Exemple PySpark à exécuter dans un environnement Spark configuré.
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
spark = SparkSession.builder.appName("demo").getOrCreate()
df = spark.createDataFrame([("A", 10), ("A", 20), ("B", 15)], ["site", "ventes"])
df.groupBy("site").agg(F.sum("ventes").alias("total")).orderBy("site").show()
~~~

Sortie attendue : A=30, B=15. Pour un petit tableau, pandas ou SQL local est plus approprié.

## 2. Kafka : topics et partitions

<figure class="dpe-webfigure"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 145" role="img" aria-label="Flux Kafka" style="width:100%;max-width:760px"><rect width="760" height="145" rx="12" fill="#15263a"/><text x="20" y="26" fill="#e1eaf5" font-size="15" font-weight="bold">Flux Kafka</text><rect x="20" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#83b9fd"/><text x="102" y="73" text-anchor="middle" fill="#83b9fd" font-size="14" font-weight="bold">Producer</text><text x="102" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Événements</text><path d="M186 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="200" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#6ee7d2"/><text x="282" y="73" text-anchor="middle" fill="#6ee7d2" font-size="14" font-weight="bold">Topic</text><text x="282" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Partitions</text><path d="M366 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="380" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#c0a5ff"/><text x="462" y="73" text-anchor="middle" fill="#c0a5ff" font-size="14" font-weight="bold">Consumer</text><text x="462" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">Groupe / offsets</text><path d="M546 82h12l-4 -4m4 4l-4 4" stroke="#b3c6dc" fill="none"/><rect x="560" y="48" width="164" height="67" rx="8" fill="#243b52" stroke="#ffbf70"/><text x="642" y="73" text-anchor="middle" fill="#ffbf70" font-size="14" font-weight="bold">Sink</text><text x="642" y="95" text-anchor="middle" fill="#e1eaf5" font-size="11">SQL / lake</text></svg><figcaption>Schéma pédagogique original — Flux Kafka.</figcaption></figure>

Kafka stocke des journaux partitionnés ; l'ordre est garanti dans une partition, pas globalement entre partitions. Les offsets permettent le suivi de progression. Une clé stable facilite le regroupement des événements d'une entité. Les consumer groups répartissent les partitions entre consommateurs.

## 3. Choisir les outils

| Outil | Fonction principale |
|---|---|
| HDFS | Stockage distribué |
| Spark | Calcul distribué batch et streaming |
| Kafka | Journal d'événements distribué |
| Flink | Calcul distribué orienté flux |
| Airflow | Orchestration |
| Iceberg | Format de table analytique |

??? question "Kafka remplace-t-il Spark ?"
    Non : Kafka transporte et conserve les événements ; Spark peut les traiter. Les deux sont complémentaires, mais inutiles si la charge ne les justifie pas.

Documentation : [Apache Spark](https://spark.apache.org/docs/latest/) · [Apache Kafka](https://kafka.apache.org/documentation/).
