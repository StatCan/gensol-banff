"""Accuracy Tests - Written by Methodology team"""
import pytest
import banff.testing
from pathlib import Path

@pytest.mark.m_auto_pass
def test_meth_editstat_01():
    banff.testing.editstat(
        indata=   Path("editstat/indata_editstat01.parq").as_posix(),
        edits="A + B + C + D = TOT1; A + E <= 20; B + C + F + H <= 50; E + F + G + H = TOT2; TOT1 + TOT2 = TOT; D >= 1; G <= 30;",
        accept_negative=False,

        expected_outedits_reduced=Path("editstat/outreducededits_editstat01.parq").as_posix(),
        expected_outedit_status=Path("editstat/outeditstatus_editstat01.parq").as_posix(),
        expected_outk_edits_status=Path("editstat/outkeditstatus_editstat01.parq").as_posix(),
        expected_outglobal_status=Path("editstat/outglobalstatus_editstat01.parq").as_posix(),
        expected_outedit_applic=Path("editstat/outeditapplic_editstat01.parq").as_posix(),
        expected_outvars_role=Path("editstat/outvarsrole_editstat01.parq").as_posix(),
        upcase_columns=True,
        expected_warning_count=None,
    )

# invoke pytest if this file is executed directly
if __name__ == "__main__":
    banff.testing.run_pytest()