# Banff (Procedures) Release Notes

## 2026-December-17 (Version `3.2.2`)

- improve handling of tables with extremely large amounts of string data
  - all output tables now use `pyarrow.large_string()` data type for string data
  - all string data now cast to `pyarrow.large_string()` upon loading into any banff procedure
  - new option, `banff.options.join_backend` determines how table joins are performed package-wide
    - default (existing behaviour) uses "pyarrow", other option is "duckdb"
      - improved backend table joining implementation handles > 2GB of string data

## 2026-October-02 (Version `3.2.1`)

- Update package dependencies:
  - Python: allow all future minor releases of nanoarrow version 0
  - C: update to nanoarrow 0.9.0

## 2026-July-16 (Version `3.2.0`)

* Dropped support for Python 3.10
* Add testing for Python 3.14
* Change version number format to remove '0' padding
* Dependency changes:
  * DuckDB dependency updated to allow 1.3.0 and below or 1.4.0 and greater, due to issues with 1.3.X versions
  * Remove upper limit on pyarrow version
  * Nanoarrow dependency updated to allow up to 0.7
  * Pandas dependency updated to add support for version 3
* Replace deprecated duckdb method `.fetch_arrow_table()` with backwards compatible `.to_arrow_table()`
* Fix bug impacting certain processing operations when using duckdb 1.4.0
* Procedure objects now have a `captured_text` attribute
  * After a procedure is run with `capture=True`, this will contain the console output text as a string
* Banff will now terminate and report an error prior to proc execution if an input table is provided with duplicated variable names, case-insensitive

### Outlier procedure changes:
Several changes have been made to the outlier procedure, both to add functionality and streamline inputs. These are documented in the outlier procedure guide and summarized below.

For clarity and consistency between outlier detection methods, accepted method parameter values are now restricted to "SG" for Sigma-Gap outlier detection and our newly introduced "HB" for Hidiroglou-Berthelot outlier detection. Previously accepted values "CURRENT", "CU", "C", "HISTORIC", "HT", "H", "RATIO", "R", "SIGMAGAP" and "S" are no longer accepted and will produce an error if specified. Note that all functionality remains; users may still apply the "HB" method to ratios and historical trends by specifying the `with_var` and/or `indata_hist` parameters, as documented in the outlier procedure guide linked above.

For the "HB" outlier detection method, new parameters `lower_p` and `upper_p` allow users to replace the interquartile distances

$`(M−Q1)`$
and
$`(Q3−M)`$

with the distance between the median and a user-specified lower percentile (`lower_p`) or upper percentile (`upper_p`).

The default values for these fields are:
  * If neither are specified: default `lower_p = 25` and `upper_p = 75`
  * If only one is specified: use symmetrical values (i.e. `100-lower_p` or `100-upper_p`)

As well, the field names on the `outsummary` table have been updated:
  * `Q1` renamed to `LowerPercentile`
  * `Q3` renamed to `UpperPercentile`

## 2025-June-2 (Version `3.01.003`)

* Various documentation updates for public github release

## 2025-January-24 (Version `3.01.002`)

* Documentation:
  * Various minor updates
  * French version of metadata-tables.md has been added
* Dependencies:
  * Duckdb and Pyarrow versions are now bound below 2 and 19, respectively, as a result of compatibility issues with pyarrow version 19 and the available versions of pandas and duckdb
    * for details, see [[Python] to_pandas() fails when pandas option 'future.infer_string' is True #45296](https://github.com/apache/arrow/issues/45296)

## 2025-January-13 (Version `3.01.001`)

The initial production release of the Python version of Banff.

* For a detailed description of new features and differences between the SAS based version, please see our [migration guide](./sas_migration_guide.md)
