"""Test the supported input and output file formats for Banff Procedures.


"""
import pytest
import banff
import pyarrow as pa
import banff.testing
import tempfile
import os

import banff._common.src.io_util.type_converters as tc

def get_indata():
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

def run_determin_ex01(indata=None, instatus=None, outdata=None, outstatus=None):
    """helper function for calling determinsitic user guide example 1"""
    if indata is None:
        indata = get_indata()

    if instatus is None:
        instatus = get_instatus()

    banff_call = banff.deterministic(
        indata=indata,
        instatus=instatus,
        outdata=outdata,
        outstatus=outstatus,
        edits="Q1 + Q2 + Q3 + Q4 - TOTAL = 0;",
        accept_negative=True,
        unit_id="ident",
        by="prov",
        trace=banff.log_level.INFO,
        capture=True
    )

    return banff_call


@pytest.mark.m_auto_pass
def test_control_call():
    """Should run without exception."""
    run_determin_ex01()

# feather in
@pytest.mark.m_auto_pass
def test_feather_in():
    # write to file
    tempdir = tempfile.gettempdir()
    indata_path = os.path.join(tempdir, "indata.feather")
    instatus_path = os.path.join(tempdir, "instatus.feather")
    tc.PAT_to_feather_file(get_indata(), indata_path)
    tc.PAT_to_feather_file(get_instatus(), instatus_path)

    # run test and control calls
    control_call = run_determin_ex01()
    test_call = run_determin_ex01(indata=indata_path, instatus=instatus_path)

    # check outdata and outstatus
    assert control_call.outdata.equals(test_call.outdata)
    assert control_call.outstatus.equals(test_call.outstatus)

# feather out
@pytest.mark.m_auto_pass
def test_feather_out():
    # setup output paths
    tempdir = tempfile.gettempdir()
    outdata_path = os.path.join(tempdir, "outdata.feather")
    outstatus_path = os.path.join(tempdir, "outstatus.feather")

    # run test and control calls
    control_call = run_determin_ex01()
    test_call = run_determin_ex01(outdata=outdata_path, outstatus=outstatus_path)

    # check outdata and outstatus
    assert control_call.outdata.equals(tc.PAT_from_feather_file(outdata_path))
    assert control_call.outstatus.equals(tc.PAT_from_feather_file(outstatus_path))

# arrow ipc in
@pytest.mark.m_auto_pass
def test_arrowipc_in():
    # write to file
    tempdir = tempfile.gettempdir()
    indata_path = os.path.join(tempdir, "indata.arrow")
    instatus_path = os.path.join(tempdir, "instatus.arrow")
    tc.PAT_to_arrowipc_file(get_indata(), indata_path)
    tc.PAT_to_arrowipc_file(get_instatus(), instatus_path)

    # run test and control calls
    control_call = run_determin_ex01()
    test_call = run_determin_ex01(indata=indata_path)

    # check outdata and outstatus
    assert control_call.outdata.equals(test_call.outdata)
    assert control_call.outstatus.equals(test_call.outstatus)

# arrow ipc out
@pytest.mark.m_auto_pass
def test_arrowipc_out():
    # setup output paths
    tempdir = tempfile.gettempdir()
    outdata_path = os.path.join(tempdir, "outdata.arrow")
    outstatus_path = os.path.join(tempdir, "outstatus.arrow")

    # run test and control calls
    control_call = run_determin_ex01()
    test_call = run_determin_ex01(outdata=outdata_path, outstatus=outstatus_path)

    # check outdata and outstatus
    assert control_call.outdata.equals(tc.PAT_from_arrowipc_file(outdata_path))
    assert control_call.outstatus.equals(tc.PAT_from_arrowipc_file(outstatus_path))

# parquet in
@pytest.mark.m_auto_pass
def test_parquet_in():
    # write to file
    tempdir = tempfile.gettempdir()
    indata_path = os.path.join(tempdir, "indata.parquet")
    instatus_path = os.path.join(tempdir, "instatus.parquet")
    tc.PAT_to_parquet_file(get_indata(), indata_path)
    tc.PAT_to_parquet_file(get_instatus(), instatus_path)

    # run test and control calls
    control_call = run_determin_ex01()
    test_call = run_determin_ex01(indata=indata_path)

    # check outdata and outstatus
    assert control_call.outdata.equals(test_call.outdata)
    assert control_call.outstatus.equals(test_call.outstatus)

# parquet out
@pytest.mark.m_auto_pass
def test_parquet_out():
    # setup output paths
    tempdir = tempfile.gettempdir()
    outdata_path = os.path.join(tempdir, "outdata.parquet")
    outstatus_path = os.path.join(tempdir, "outstatus.parquet")

    # run test and control calls
    control_call = run_determin_ex01()
    test_call = run_determin_ex01(outdata=outdata_path, outstatus=outstatus_path)

    # check outdata and outstatus
    assert control_call.outdata.equals(tc.PAT_from_parquet_file(outdata_path))
    assert control_call.outstatus.equals(tc.PAT_from_parquet_file(outstatus_path))

# parquet folder in?

# parquet folder out?



# invoke pytest if this file is executed directly
if __name__ == "__main__":
    banff.testing.run_pytest()