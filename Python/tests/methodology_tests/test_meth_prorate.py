"""Accuracy Tests - Written by Methodology team"""
import pytest
import banff.testing
from pathlib import Path

@pytest.mark.m_auto_pass
def test_meth_prorate_01():
    banff.testing.prorate(
        indata=Path("prorate/indata_prorate01.parq").as_posix(),
        instatus=Path("prorate/instatus_prorate01.parq").as_posix(),
        edits= "0.5VA + 1.5VB + 3VC + VD = TOT1; .5VE + VF + 10VG + 0.25VH = TOT2; TOT1 + .9TOT2 = GT;",
        decimal= 0,
        lower_bound= -10,
        upper_bound= 999,
        modifier= "A",
        accept_negative=True,
        unit_id= "IDENT",

        expected_outdata=Path("prorate/outdata_prorate01.parq").as_posix(),
        expected_outreject=Path("prorate/outreject_prorate01.parq").as_posix(),
        expected_outstatus=Path("prorate/outstatus_prorate01.parq").as_posix(),
        upcase_columns=True,
        expected_warning_count=None,
    )

# invoke pytest if this file is executed directly
if __name__ == "__main__":
    banff.testing.run_pytest()