"""Accuracy Tests - Written by Methodology team"""
import pytest
import banff.testing
from pathlib import Path

@pytest.mark.m_auto_pass
def test_meth_outlier_01a():
    banff.testing.outlier(
        indata=Path("outlier/indata_outlier01.parq").as_posix(),
        method= "HB",
        mii= 3,
        mei= 2,
        outlier_stats= True,
        unit_id= "ident",
        var= "V1",
        with_var= "V2",

        expected_outstatus=Path("outlier/outstatus_outlier01_a.parq").as_posix(),
        expected_outstatus_detailed=Path("outlier/outstatus_detailed_outlier01_a.parq").as_posix(),
        upcase_columns=True,
        expected_warning_count=None,
    )

@pytest.mark.m_auto_pass
def test_meth_outlier_01b():
    banff.testing.outlier(
        indata=Path("outlier/indata_outlier01.parq").as_posix(),
        method="sg",
        beta_i= 1.5,
        beta_e= 0.5,
        outlier_stats= True,
        unit_id= "ident",
        var= "V1",
        with_var= "V2",

        expected_outstatus=Path("outlier/outstatus_outlier01_b.parq").as_posix(),
        expected_outstatus_detailed=Path("outlier/outstatus_detailed_outlier01_b.parq").as_posix(),
        upcase_columns=True,
        expected_warning_count=None,
    )

@pytest.mark.m_auto_pass
def test_meth_outlier_01c():
    banff.testing.outlier(
        indata=Path("outlier/indata_outlier01.parq").as_posix(),
        method="sg",
        beta_i= 1.5,
        beta_e= 0.3,
        outlier_stats= True,
        unit_id= "ident",
        var= "V1",
        with_var= "V2",

        expected_outstatus=Path("outlier/outstatus_outlier01_c.parq").as_posix(),
        expected_outstatus_detailed=Path("outlier/outstatus_detailed_outlier01_c.parq").as_posix(),
        upcase_columns=True,
        expected_warning_count=None,
    )

@pytest.mark.m_auto_pass
def test_meth_outlier_02():
    banff.testing.outlier(
        indata=Path("outlier/indata_outlier02.parq").as_posix(),
        method= "HB",
        mei= 2.5,
        outlier_stats= True,
        unit_id= "ident",
        var= "var2",
        with_var= "var1",

        expected_outstatus=Path("outlier/outstatus_outlier02.parq").as_posix(),
        expected_outstatus_detailed=Path("outlier/outstatus_detailed_outlier02.parq").as_posix(),
        upcase_columns=True,
        expected_warning_count=None,
    )

# invoke pytest if this file is executed directly
if __name__ == "__main__":
    banff.testing.run_pytest()