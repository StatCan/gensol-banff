"""Demonstrate Arrow IPC File format."""
import tempfile
from pathlib import Path
import pyarrow as pa
import banff


def get_indata():
    """Create and return a pyarrow table suitable for use by deterministic procedure."""
    schema = pa.schema([
        ("ident", pa.string()),
        ("TOTAL", pa.int32()),
        ("Q1", pa.int32()),
        ("Q2", pa.int32()),
        ("Q3", pa.int32()),
        ("Q4", pa.int32()),
        ("staff", pa.int32()),
        ("prov", pa.int32()),
    ])
    data = {
        "ident": ["REC01", "REC02", "REC03", "REC04", "REC05", "REC06", "REC07", "REC08", "REC09", "REC10", "REC11"],
        "TOTAL": [500, 750, 400, 1000, 3000, 50, 600, 900, 2500, 800, -25],
        "Q1": [100, 200, 80, 150, 500, 10, 110, 175, 400, 11, -10],
        "Q2": [125, 170, 90, 250, 500, 15, 140, 999, 555, 12, -5],
        "Q3": [125, 130, 100, 350, 1000, 500, 230, 999, 600, 13, -5],
        "Q4": [150, 250, 130, 250, 1000, 20, 45, 300, 5000, 14, -10],
        "staff": [2000, 2500, 1500, 3500, 5000, 100, 2400, 3000, 89, 2800, 3000],
        "prov": [24, 24, 24, 24, 24, 24, 30, 30, 30, 30, 30],
    }
    tbl = pa.Table.from_pydict(data, schema)

    return tbl

def get_instatus():
    """Create and return a pyarrow table suitable for use by deterministic procedure."""
    schema = pa.schema([
        ("fieldid", pa.string()),
        ("status", pa.string()),
        ("ident", pa.string()),
    ])
    data = {
        "fieldid": ["Q3", "Q4", "Q2", "Q3", "Q4", "staff", "Q1", "Q2", "Q3", "Q4", "Q4"],
        "status": ["FTI", "FTI", "FTI", "FTI", "FTI", "FTI", "FTI", "FTI", "FTI", "FTI", "FTI"],
        "ident": ["REC06", "REC07", "REC08", "REC08", "REC09", "REC09", "REC10", "REC10", "REC10", "REC10", "REC11"],
    }
    tbl = pa.Table.from_pydict(data, schema)

    return tbl

tempdir = tempfile.gettempdir()
indata_path = Path(tempdir) / "indata.arrow"
outdata_path = Path(tempdir) / "outdata.arrow"
indata = get_indata()
with pa.ipc.new_file(str(indata_path), schema=indata.schema) as writer:
    writer.write_table(indata)

banff_call = banff.deterministic(
    indata=indata_path,
    instatus=get_instatus(),
    outdata=outdata_path,
    edits="Q1 + Q2 + Q3 + Q4 - TOTAL = 0;",
    accept_negative=True,
    unit_id="ident",
    by="prov",
    trace=banff.log_level.INFO,  # INFO level prints file paths to log
)
