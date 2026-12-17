"""Accuracy Tests - Written by Methodology team"""
import pytest
import banff.testing
from pathlib import Path

@pytest.mark.m_auto_pass
def test_meth_errorloc_01():
    banff.testing.errorloc(
        indata=   Path("errorloc/indata_errorloc01.parq").as_posix(),
        edits="x1+x2<=50; x3>=100;",
        cardinality = 1,
        seed = 1,
        unit_id = "REC",
        by = "A1 A2",

        expected_outreject=Path("errorloc/outreject_errorloc01.parq").as_posix(),
        expected_outstatus=Path("errorloc/outstatus_errorloc01.parq").as_posix(),
        upcase_columns=True,
        expected_warning_count=None,
    )

# invoke pytest if this file is executed directly
if __name__ == "__main__":
    banff.testing.run_pytest()