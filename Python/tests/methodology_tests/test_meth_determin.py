"""Accuracy Tests - Written by Methodology team"""
import banff.testing
import pytest
from pathlib import Path

@pytest.mark.m_auto_pass
def test_meth_determin_01():
    banff.testing.determin(
        indata=   Path("determin/indata_determin01.parq").as_posix(),
        instatus= Path("determin/instatus_determin01.parq").as_posix(),
        edits= "VA >= 0.001; VC >= 0.0001; VE >= 0.0001; VA + VB + VC + VD = TOT1; VE + VF + VG = TOT2; TOT1 + TOT2 = GT;",
        unit_id = "REC",

        expected_outdata=Path("determin/outdata_determin01.parq").as_posix(),
        expected_outstatus=Path("determin/outstatus_determin01.parq").as_posix(),
        upcase_columns=True,
        expected_warning_count=None,
    )

@pytest.mark.m_auto_pass
def test_meth_determin_02():
    banff.testing.determin(
        indata=Path("determin/indata_determin02.parq").as_posix(),
        instatus=Path("determin/instatus_determin02.parq").as_posix(),
        edits= "TOT-0.1*ABSTOT<=SUM; SUM<=TOT+0.1*ABSTOT; ABSTOT>=0; TOT=TOT2;",
        unit_id = "IDENT",
        accept_negative=True,

        expected_outdata=Path("determin/outdata_determin02.parq").as_posix(),
        expected_outstatus=Path("determin/outstatus_determin02.parq").as_posix(),
        upcase_columns=True,
        expected_warning_count=None,
    )

# invoke pytest if this file is executed directly
if __name__ == "__main__":
    banff.testing.run_pytest()