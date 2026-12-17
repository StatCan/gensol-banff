"""Accuracy Tests - Written by Methodology team"""
import pytest
import banff.testing
from pathlib import Path

@pytest.mark.m_auto_pass
def test_meth_estimator_01():
    banff.testing.estimato(
        indata=     Path("estimator/indata_estimator01.parq").as_posix(),
        instatus=   Path("estimator/instatus_estimator01.parq").as_posix(),
        indata_hist=Path("estimator/inhist_estimator01.parq").as_posix(),
        inestimator=Path("estimator/estimat_estimator01.parq").as_posix(),
        unit_id= "IDENT",

        expected_outacceptable= Path("estimator/outaccept_estimator01.parq").as_posix(),
        expected_outdata=       Path("estimator/outdata_estimator01.parq").as_posix(),
        expected_outest_ef=     Path("estimator/outestef_estimator01.parq").as_posix(),
        expected_outest_lr=     Path("estimator/outestlr_estimator01.parq").as_posix(),
        expected_outest_parm=   Path("estimator/outest_parms_estimator01.parq").as_posix(),
        expected_outstatus=     Path("estimator/outstatus_estimator01.parq").as_posix(),
        upcase_columns=True,
        expected_warning_count=None,
    )

# invoke pytest if this file is executed directly
if __name__ == "__main__":
    banff.testing.run_pytest()