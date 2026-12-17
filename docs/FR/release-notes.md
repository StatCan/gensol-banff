# Banff (Procedures) Release Notes

## 2026-Décembre-17 (Version `3.2.2`)

- Amélioration de la gestion des tableaux contenant d'énormes quantités de données textuelles
  - tous les tableaux en sortie utilisent désormais le type de données `pyarrow.large_string()` pour les données textuelles
  - toutes les données textuelles sont maintenant converties en `pyarrow.large_string()` lors de leur chargement dans toute procédure banff
  - la nouvelle option `banff.options.join_backend` détermine comment les jointures de tableaux sont effectuées à l'échelle du paquet
    - la valeur par défaut (comportement existant) utilise "pyarrow", l'autre option est "duckdb"
      - la mise en œuvre améliorée des jointures de tableaux côté moteur prend en charge > 2GB de données textuelles

## 2026-Octobre-02 (Version `3.2.1`)

- Mise à jour des dépendances des paquets:
  - Python: autoriser toutes les futures versions mineures de nanoarrow 0
  - C: mettre à jour vers nanoarrow 0.9.0

## 2026-Juillet-16 (Version `3.2.0`)

* Fin de la prise en charge de Python 3.10
* Ajouter des tests pour Python 3.14
* Modifier le format du numéro de version pour supprimer les '0' de remplissage
* Modifications des dépendances:
  * Mise à jour de la dépendance DuckDB pour permettre l'utilisation des versions 1.4.0 et supérieures ou 1.3.0 et inférieures
  * Supprimer la limite supérieure de version pour pyarrow
  * Mise à jour de la dépendance nanoarrow pour permettre jusqu'à la version 0.7
  * Mise à jour de la dépendance pandas pour ajouter la prise en charge de la version 3
* Remplacer la méthode obsolète `.fetch_arrow_table()` de DuckDB par la méthode `.to_arrow_table()`, qui assure la compatibilité ascendante
* Correction d'un bug affectant certaines opérations de traitement lors de l'utilisation de la version de duckdb 1.4.0
* Les objets de procédure ont maintenant un attribut `captured_text`.
  * Après l'exécution d'une procédure avec `capture=True`, cet attribut contiendra le texte de sortie de la console sous forme de chaîne de caractères
* Banff se terminera désormais et signalera une erreur avant l'exécution de la procédure si une table d'entrée est fournie avec des noms de variables dupliqués, sans tenir compte des majuscules et des minuscules

### Modifications apportées à la procédure Outlier:
Plusieurs modifications ont été apportées à la procédure Outlier, tant pour ajouter des fonctionnalités que pour simplifier les entrées. Celles-ci sont documentées dans le guide de la procédure Outlier et résumées ci-dessous.

Par souci de clarté et d'uniformité entre les méthodes de détection des valeurs aberrantes, les valeurs acceptées pour le paramètre de méthode sont désormais limitées à "SG" pour la détection par écart sigma (Sigma-Gap) et à notre nouvelle valeur "HB" pour la détection selon la méthode Hidiroglou-Berthelot. Les valeurs acceptées auparavant, soit "CURRENT", "CU", "C", "HISTORIC", "HT", "H", "RATIO", "R", "SIGMAGAP" et "S", ne sont plus acceptées et entraîneront une erreur si elles sont précisées. Veuillez noter que toutes les fonctionnalités demeurent disponibles; les utilisateurs peuvent toujours appliquer la méthode "HB" aux ratios et aux tendances historiques en précisant les paramètres `with_var` ou `indata_hist` (ou les deux), comme il est indiqué dans le guide de la procédure Outlier mis en lien ci-dessus.

Pour la méthode de détection des valeurs aberrantes "HB", les nouveaux paramètres `lower_p` et `upper_p` permettent aux utilisateurs de remplacer les distances interquartiles

$`(M−Q1)`$
et
$`(Q3−M)`$

par la distance entre la médiane et un centile inférieur (`lower_p`) ou un centile supérieur (`upper_p`) précisé par l'utilisateur.

Les valeurs par défaut de ces champs sont les suivantes:
  * Si aucun des deux n'est précisé: utiliser par défaut `lower_p = 25` et `upper_p = 75`
  * Si un seul est précisé: utiliser des valeurs symétriques (`upper_p = 100-lower_p` ou `lower_p = 100-upper_p`)

De plus, les noms de champs dans la table outsummary ont été mis à jour :
* `Q1` a été renommé en `LowerPercentile`
* `Q3` a été renommé en `UpperPercentile`

## 2025-Juin-2 (Version `3.01.003`)

* Diverses mises à jour de la documentation pour la version publique sur github

## 2025-janvier-24 (Version `3.01.002`)

* Documentation :
  * Diverses mises à jour mineures
  * La version française de metadata-tables.md a été ajoutée.
* Dépendances :
  * Les versions de Duckdb et de Pyarrow sont maintenant limitées à moins à 2 et 19, respectivement, suite à des problèmes de compatibilité avec la version 19 de pyarrow et les versions disponibles de pandas et de duckdb.
    * pour plus de détails, voir [[Python] to_pandas() fails when pandas option 'future.infer_string' is True #45296](https://github.com/apache/arrow/issues/45296)

## 2025-janvier-13 (Version `3.01.001`)

Version de production initiale de la version Python du Banff.

* Pour une description détaillée des nouvelles fonctionnalités et des différences entre les versions basées sur SAS, veuillez consulter notre [guide de migration](./sas_migration_guide.md)
