"""A place for functions which perform pre or post processing in relation to the input or output of datasets to or from Procedures."""

import duckdb
import pandas as pd
import pyarrow as pa
import pyarrow.compute as pc

from ..config import (
    JoinBackend,
    options,
)
from ..exceptions import ProcessingError
from ..io_util.normalization import match_case
from ..nls import _


def add_status_by_vars(ds_stat, ds_data, unit_id=None, by=None):
    """Add BY variables to input status dataset.

        Filters `ds_stat` down to `unit_id`, 'FIELDID', and 'STATUS', then
        add `by` variables from `ds_data`, matching on `unit_id` in a safe
        case insensitive manner.

        ds_stat     - instatus or instatus_hist dataset, `pandas.DataFrame`
        ds_data     - indata or indata_hist dataset, `pandas.DataFrame`
        unit_id     - name of unit_id, `str`
        by          - list of 0+ variable names, `str`

    pandas support via `pandas.DataFrame.join()`
        Research indicates this as possibly more efficient than `pandas.merge()`.
        Join always happens on the "index", so `.set_index()` is used to specify which
        column to join the dataframes on.
            - calls `.reset_index()` on merged dataset, to restore that column

    pyarrow support via `pyarrow.Table.join()`
        Nothing to really note here.

    Case Insensitivity (safely)
        Merging/joining pandas dataframes is a case sensitive operation.
        Procedures are case insensitive with respect to variable (column) names provided in:
            - datasets
            - edit strings
            - parameters

        In this function, case insensitivity is implemented without modifying the
        case of either dataset, instead generating dataset-case-specific metadata.
        - see `match_case()` for details
    """
    # replace defaults
    by      = "" if by is None  else by
    unit_id = "" if unit_id is None else unit_id

    # validate input types
    if not (
        isinstance(ds_stat, (pd.DataFrame, pa.Table))
        and isinstance (ds_data, (pd.DataFrame, pa.Table))
    ):
        mesg = _("Invalid type: `{}` only supports types: {}").format("add_status_by_vars()", "`pandas.DataFrame`, `pyarrow.Table`")
        raise TypeError(mesg)
    if type(ds_stat) is not type(ds_data):
        mesg = _("Invalid type: `{}` requires identically typed datasets").format("add_status_by_vars()")
        raise TypeError(mesg)

    ## calculate unit_id for each dataset
    unit_id_data = match_case(unit_id, ds_data)[0]
    unit_id_stat = match_case(unit_id, ds_stat)[0]

    ## generate select list for status dataset
    select_stat = match_case(
        list_source=f"{unit_id} FiElDiD sTAtuS",
        target=ds_stat,
    )

    ## generate select list for data dataset
    select_data = match_case(
        list_source=f"{by} {unit_id}",
        target=ds_data,
    )


    if isinstance(ds_stat, pd.DataFrame):
        # `pandas.DataFrame.join()`
        # Research indicates this as possibly more efficient than `pandas.merge()`.
        #   - call `.set_index()` on both datasets to specify the column to merge on
        #   - use `select_data` to filter data dataset down to `unit_id` and `by` vars
        #   - use `select_stat` to filter stat dataset down to minimum set of mandatory columns
        ds_stat = ds_stat[select_stat].set_index(unit_id_stat)
        ds_data = ds_data[select_data].set_index(unit_id_data)
        merged = ds_stat.join(ds_data, how="inner")

        # call `.reset_index()` on merged dataset to restore stat's `unit_id`
        return merged.reset_index(names=unit_id_stat)

    if isinstance(ds_stat, pa.Table):
        ds_stat = ds_stat.select(select_stat)
        ds_data = ds_data.select(select_data)

        def join_pyarrow():
            """Use inner function to avoid repeating in `try` and `except`."""
            return join_arrow_tables(
                left=ds_stat,
                right=ds_data,
                keys=unit_id_stat,
                right_keys=unit_id_data,
                join_type="inner",
                backend=JoinBackend.PYARROW,
            )

        try:
            merged = join_pyarrow()
        except pa.ArrowInvalid:
            # likely caused by inconsistent string data types, try again
            ds_stat = handle_arrow_string_data(ds_stat)
            ds_data = handle_arrow_string_data(ds_data)
            merged = join_pyarrow()

        return merged

    mesg = _("Invalid type: `{}` only supports types: {}").format("add_status_by_vars()", "`pandas.DataFrame`, `pyarrow.Table`")
    raise TypeError(mesg)

def duckdb_connect():
    """Create and return a duckdb connection."""
    return duckdb.connect(database=":memory:")

def duckdb_load_table(db_conn, tbl_to_load, db_table_name):
    """Load table into duckdb under specified name.

    Loads `tbl_to_load` into a duckdb table named `db_table_name`.

    If pandas 3.0 dtype "str" dtype causes issues, such as with
    duckdb==1.4.3, convert to "string" dtype.
    """
    for _unused in range(2):  # loop: to not repeat the `try` clause
        try:
            db_conn.sql(f"CREATE TABLE {db_table_name} AS SELECT * from tbl_to_load")  # noqa: S608 # no user arguments here, no concerns
            break
        except duckdb.NotImplementedException as e:
            if isinstance(tbl_to_load, pd.DataFrame) and "'str' not recognized" in e.args[0]:
                str_col = tbl_to_load.select_dtypes("str").columns
                tbl_to_load[str_col] = tbl_to_load[str_col].astype("string")

def flag_rows_where(ds_in, where_stmt, new_col_name="_exclude", flag_value="E"):
    """Add a new 'flag' string column with a value flagging certain records.

    Add a new string column, `new_col_name`, to a intermediate dataset.
    For records matching `where_stmt`, set the value to `flag_value`.
    Unflagged records will have a null (missing) value.

    Returns the modified dataset and new column name (may differ from `new_col_name`).

    If `new_col_name` exists
        A case insensitive search for `new_col_name` is performed
        If any matches are found, a random numeric suffix will be added
        to the new column name.  The new random name isn't validated.

    Use Case: add 'exclude' flag to indata or indata_hist datasets
    """
    temp_table_name="ds_temp"

    conn = duckdb_connect()

    try:
        # import into duckdb table
        duckdb_load_table(conn, ds_in, temp_table_name)

        # if column exists (case insensitive)
        if conn.sql(f"""
            SELECT * FROM information_schema.columns
            WHERE table_name='{temp_table_name}' AND LOWER(column_name)=LOWER('{new_col_name}')
        """).to_arrow_table().num_rows > 0:  # noqa: S608 # private temporary database, no concerns
            # add a random suffix
            # Code Quality: ruff rule S311 ignored as this code is not related to security
            import random
            new_col_name=f"{new_col_name}_{str(random.randint(1000,9999))}"  # noqa: S311

        # modify
        conn.sql(f"ALTER TABLE {temp_table_name} ADD COLUMN {new_col_name} VARCHAR")  # noqa: S608 # private temporary database, no concerns
        conn.sql(f"UPDATE {temp_table_name} SET {new_col_name} = '{flag_value}' WHERE {where_stmt}")  # noqa: S608 # private temporary database, no concerns

        # export from duckdb
        if isinstance(ds_in, pd.DataFrame):
            ds_out = conn.sql(f"SELECT * from {temp_table_name}").df()  # noqa: S608 # private temporary database, no concerns
            ds_out = handle_pandas_string_data(ds_out)
        elif isinstance(ds_in, pa.Table):
            ds_out = conn.sql(f"SELECT * from {temp_table_name}").to_arrow_table()  # noqa: S608 # private temporary database, no concerns
    finally:
        conn.close()

    return ds_out, new_col_name

def handle_arrow_string_data(ds, dest_type=None, pandas_exception: bool = False):
    """Return new Table with all string data converted to one datatype.

    Casts pyarrow.Table `ds` string columns (string and large_string) to `dest_type`.
    By default `dest_type` is `pa.large_string()`.

    If `ds` is `None`, it is returned as-is.
    If `ds` is `pandas.DataFrame` and `pandas_exception` is `False`, it is returned as-is.
    """
    if ds is None:
        return None

    if isinstance(ds, pd.DataFrame):
        if pandas_exception:
            mesg = _("Invalid type: `{}` only supports types: {}").format("handle_arrow_string_data(pandas_exception=True,...)", "`pyarrow.Table`, `None`")
            raise TypeError(mesg)
        return ds

    if dest_type is None:
        dest_type = pa.large_string()

    new_fields=[]
    for col in ds.schema:
        if (
            pa.types.is_large_string(col.type)
            or pa.types.is_string(col.type)
        ):
            new_fields.append(col.with_type(dest_type))
        else:
            new_fields.append(col)
    new_schema = pa.schema(new_fields)

    # only cast dataset if changes were made to schema
    if not new_schema.equals(ds.schema):
        ds = ds.cast(new_schema)

    return ds

def handle_pandas_string_data(df):
    """Force string columns to use nullable string datatype.

    Pandas 2.x often has issues loading "missing" *string* values.  In some cases
    the column's type will become lost and assumed to be numeric.  To avoid this,
    code below forceably converts the column to a string type such that it will
    be identified as an arrow string when received by C code.
    """
    # get character columns
    char_columns = df.select_dtypes(object).columns

    # convert to string
        ##### Implementation Choices #####
        # To convert character data to properly nullable string types,
        # ensuring Pandas 2.x default settings don't lose track of column type when all rows are "missing"
        # the following advice was followed, taken from: https://pandas.pydata.org/docs/user_guide/pyarrow.html
        ## > The string alias "string[pyarrow]" maps to pd.StringDtype("pyarrow")
        ## > which is not equivalent to specifying dtype=pd.ArrowDtype(pa.string()).
        ## > Generally, operations on the data will behave similarly
        ## > except pd.StringDtype("pyarrow") can return NumPy-backed nullable types
        ## > while pd.ArrowDtype(pa.string()) will return ArrowDtype.
    df[char_columns] = df[char_columns].astype(pd.StringDtype(storage="pyarrow"))
    return df

def remove_rows_where(ds_in, where_stmt):
    """Remove (delete/drop) certain records.

    Remove rows that match `where_stmt`
    """
    temp_table_name="ds_temp"

    conn = duckdb_connect()

    try:
        # import into duckdb table
        duckdb_load_table(conn, ds_in, temp_table_name)

        # modify
        conn.sql(f"DELETE FROM {temp_table_name} WHERE {where_stmt}")  # noqa: S608 # private temporary database, no concerns

        # export from duckdb
        if isinstance(ds_in, pd.DataFrame):
            ds_out = conn.sql(f"SELECT * from {temp_table_name}").df()  # noqa: S608 # private temporary database, no concerns
            ds_out = handle_pandas_string_data(ds_out)
        elif isinstance(ds_in, pa.Table):
            ds_out = conn.sql(f"SELECT * from {temp_table_name}").to_arrow_table()  # noqa: S608 # private temporary database, no concerns
    finally:
        conn.close()

    return ds_out

def sort_dataset(dataset, by=None, case_sensitive=False, inplace=False):
    """Sort dataset in ascending order in order of `by` variable list.

    When `case_sensitive=False` (default), the dataset's column names
    are normalized prior to sorting and restored after.

    If no variables are passed, the original dataset is returned.
    If dataset format is not supported, a `TypeError` is raised.
    """
    if by is None or dataset is None:
        return dataset

    # validate input types
    if not isinstance(dataset, (pd.DataFrame, pa.Table)):
        mesg = _("Invalid type: `{}` only supports types: {}").format("sort_dataset()", "`pandas.DataFrame`, `pyarrow.Table`")
        raise TypeError(mesg)

    # convert by `str` to `list`
    if isinstance(by, str):
        by = by.split()

    if len(by) == 0:
        return dataset

    if not case_sensitive:
        by = match_case(list_source=by, target=dataset)

    # sort dataset
    if isinstance(dataset, pd.DataFrame):
        sorted_ds = dataset.sort_values(
            by=by,
            inplace=inplace,
            ignore_index=True,
        )
    elif isinstance(dataset, pa.Table):
        pa_by = []
        for b in by:
            # pyarrow needs tuples which contain column and sort order
            pa_by += [(b, "ascending")]

        sorted_ds = dataset.sort_by(pa_by)

    return sorted_ds

def join_arrow_tables(  # noqa: PLR0917
        left: pa.Table,
        right: pa.Table,
        keys: list[str],
        join_type: str,
        right_suffix: str | None = None,
        left_suffix: str | None = None,
        dbconn: duckdb.DuckDBPyConnection | None = None,
        restore_types: bool = True,
        backend: JoinBackend | None = None,
        **kwargs,
) -> pa.Table:
    """Join pyarrow Tables: frontend.

    Join two `pyarrow.Table` using one of various backends.
    """
    # validate backend (also upgrade strings), or use default
    backend = options.join_backend if backend is None else JoinBackend(backend)

    match backend:
        case JoinBackend.PYARROW:
            return _join_arrow_tables_impl__pyarrow(
                left=left,
                right=right,
                keys=keys,
                join_type=join_type,
                right_suffix=right_suffix,
                left_suffix=left_suffix,
                **kwargs,
            )
        case JoinBackend.DUCKDB:
            return _join_arrow_tables_impl__duckdb(
                    left=left,
                    right=right,
                    keys=keys,
                    join_type=join_type,
                    right_suffix=right_suffix,
                    left_suffix=left_suffix,
                    dbconn=dbconn,
                    restore_types=restore_types,
                )
        case _:
            mesg = _("Unsupported join backend: {}").format(backend)
            raise ValueError(mesg)

def _join_arrow_tables_impl__pyarrow(  # noqa: PLR0917
        left: pa.Table,
        right: pa.Table,
        keys: list[str],
        join_type: str,
        right_suffix: str | None = None,
        left_suffix: str | None = None,
        **kwargs,
) -> pa.Table:
    """Join pyarrow Tables: backend - pyarrow."""
    return left.join(
        right_table=right,
        keys=keys,
        join_type=join_type,
        right_suffix=right_suffix,
        left_suffix=left_suffix,
        **kwargs,
    )

def _join_arrow_tables_impl__duckdb(  # noqa: PLR0917
        left: pa.Table,
        right: pa.Table,
        keys: list[str],
        join_type: str,
        right_suffix: str | None = None,
        left_suffix: str | None = None,
        dbconn: duckdb.DuckDBPyConnection | None = None,
        restore_types: bool = True,
) -> pa.Table:
    """Join pyarrow Tables: backend - duckdb.

    Implemented in DuckDB, joins two pyarrow tables.  This was written as a workaround
    for a bug in `pyarrow.Table.join()`, therefore is minimal.

    `restore_types` casts the resulting columns to those found in the original right
    and left tables (left winning in conflicts).  This feature may fail when used
    with `_suffix` options.

    This implementation may treat column names without case sensitivity.
    """
    # TODO: check case sensitivity, should treat different case as different string
    if isinstance(keys, str):
        keys=[keys]

    match join_type:
        case "left anti":
            sql = f"""
                SELECT l.*
                FROM left_tbl l
                ANTI JOIN right_tbl r
                USING ({", ".join(keys)})
            """  # noqa: S608
        case "inner" | "left outer":
            # handle `_suffix` parameters
            left_nonkeys = {c for c in left.column_names if c not in keys}
            right_nonkeys = {c for c in right.column_names if c not in keys}
            overlapping = left_nonkeys & right_nonkeys

            select_parts = []
            # Left columns, including key columns
            for c in left.column_names:
                if c in keys:
                    select_parts.append(f"l.{c}")
                elif left_suffix and c in overlapping:
                    select_parts.append(f"l.{c} AS {c}{left_suffix}")
                else:
                    select_parts.append(f"l.{c}")
            # Right columns, skipping key columns
            for c in right.column_names:
                if c in keys:
                    continue  # keys added from left table
                if right_suffix and c in overlapping:
                    select_parts.append(f"r.{c} AS {c}{right_suffix}")
                else:
                    select_parts.append(f"r.{c}")

            join_sql = "INNER JOIN" if join_type == "inner" else "LEFT OUTER JOIN"

            sql = f"""
                SELECT {', '.join(select_parts)}
                FROM left_tbl l
                {join_sql} right_tbl r
                USING ({', '.join(keys)})
            """  # noqa: S608

    # connect
    close_dbconn=False
    if dbconn is None:
        dbconn = duckdb.connect(database=":memory:")
        close_dbconn=True

    # temporarily register tables
    dbconn.register("left_tbl", left)
    dbconn.register("right_tbl", right)
    try:
        result = dbconn.sql(sql).to_arrow_table()
    except Exception as e:
        raise ProcessingError(sql) from e
    finally:
        dbconn.unregister("left_tbl")
        dbconn.unregister("right_tbl")
        if close_dbconn:
            dbconn.close()

    if restore_types:
        # restore types from both tables, left wins conflicts
        result = restore_arrow_types(result=result, reference_schema=right.schema)
        result = restore_arrow_types(result=result, reference_schema=left.schema)

    return result

def restore_arrow_types(result: pa.Table, reference_schema: pa.Schema) -> pa.Table:
    """Restore column type information that may be lost for certain types after applying process controls.

    Some column dtypes such as pyarrow dictionary or pandas categorical may be converted to the most
    appropriate SQL data type such as VARCHAR for string dictionaries when executing a duckdb SQL query.
    Then when the query result is converted with `to_arrow_table()` the dictionary column is converted
    to string. In order to avoid this we must store the original table schema and apply it to the result.

    :param result: The table resulting from applying a process control using `duckdb.sql().to_arrow_table()`
    :type result: pa.Table
    :param reference_schema: The schema of the original table before the process control was applied.
    :type reference_schema: pa.Schema
    :return: The `result` table with any columns common to the original table set to the original schema.
    :rtype: pa.Table
    """
    for ref_field in reference_schema:
        # Only update columns that exist on the result table and that have a different dtype
        if(ref_field.name not in result.column_names
            or result.schema.field(ref_field.name).type == ref_field.type):
            continue

        idx = result.schema.get_field_index(ref_field.name)

        # dictionary types must be handled specially to convert properly
        if pa.types.is_dictionary(ref_field.type):
            col = pc.dictionary_encode(result[ref_field.name]).cast(ref_field.type)
        else:
            col = result[ref_field.name].cast(ref_field.type)

        result = result.set_column(idx, ref_field, col)

    return result
