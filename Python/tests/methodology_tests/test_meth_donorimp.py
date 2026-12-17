"""Accuracy Tests - Written by Methodology team"""
import banff.testing
import pytest
from pathlib import Path

@pytest.mark.m_auto_pass
def test_meth_donorimp_01():
    banff.testing.donorimp(
        indata=Path("donorimp/indata_donorimp01.parq").as_posix(),
        instatus=Path("donorimp/instatus_donorimp01.parq").as_posix(),
        edits=     "Q1 + Q2 + Q3 + Q4 = total;",
        post_edits="Q1 + Q2 + Q3 + Q4 - total <= 0;",
        min_donors = 1,
        percent_donors = 1,
        n = 3,
        seed=1,
        eligdon= "any",
        outmatching_fields=True,
        accept_negative=True,
        unit_id= "ident",
        must_match= "staff",

        expected_outdata=Path("donorimp/outdata_donorimp01.parq").as_posix(),
        expected_outstatus=Path("donorimp/outstatus_donorimp01.parq").as_posix(),
        expected_outdonormap=Path("donorimp/outdonormap_donorimp01.parq").as_posix(),
        expected_outmatching_fields=Path("donorimp/outmatching_fields_donorimp01.parq").as_posix(),
        upcase_columns=True,
        drop_columns="__INDEX_LEVEL_0__",  # should just update the dataset and delete this line
        expected_warning_count=None,
    )

@pytest.mark.m_auto_pass
def test_meth_donorimp_02_a():
    banff.testing.donorimp(
        indata=Path("donorimp/indata_donorimp02.parq").as_posix(),
        instatus=Path("donorimp/instatus_donorimp02.parq").as_posix(),
        edits="VAR1>=0; VAR2>=0; VAR1<=VAR2;",
        min_donors = 1,
        percent_donors = 1,
        n = 25,
        n_limit= 2,
        seed = 100,
        outmatching_fields=True,
        unit_id= "ident",
        must_match= "VAR2",
        by = "AREA",

        expected_outdata=Path("donorimp/outdata_donorimp02_a.parq").as_posix(),
        expected_outstatus=Path("donorimp/outstatus_donorimp02_a.parq").as_posix(),
        expected_outdonormap=Path("donorimp/outdonormap_donorimp02_a.parq").as_posix(),
        expected_outmatching_fields=Path("donorimp/outmatching_fields_donorimp02_a.parq").as_posix(),
        upcase_columns=True,
        drop_columns="__INDEX_LEVEL_0__",  # should just update the dataset and delete this line
        expected_warning_count=None,
    )

@pytest.mark.m_auto_pass
def test_meth_donorimp_02_b():
    banff.testing.donorimp(
        indata=Path("donorimp/indata_donorimp02.parq").as_posix(),
        instatus=Path("donorimp/instatus_donorimp02.parq").as_posix(),
        edits="VAR1>=0; VAR2>=0; VAR1<=VAR2;",
        min_donors = 1,
        percent_donors = 1,
        n = 25,
        mrl=1.5,
        seed = 100,
        outmatching_fields=True,
        unit_id= "ident",
        must_match= "VAR2",
        by = "AREA",

        expected_outdata=Path("donorimp/outdata_donorimp02_b.parq").as_posix(),
        expected_outstatus=Path("donorimp/outstatus_donorimp02_b.parq").as_posix(),
        expected_outdonormap=Path("donorimp/outdonormap_donorimp02_b.parq").as_posix(),
        expected_outmatching_fields=Path("donorimp/outmatching_fields_donorimp02_b.parq").as_posix(),
        upcase_columns=True,
        drop_columns="__INDEX_LEVEL_0__",  # should just update the dataset and delete this line
        expected_warning_count=None,
    )

@pytest.mark.m_auto_pass
def test_meth_donorimp_02_c():
    banff.testing.donorimp(
        indata=Path("donorimp/indata_donorimp02.parq").as_posix(),
        instatus=Path("donorimp/instatus_donorimp02.parq").as_posix(),
        edits="VAR1>=0; VAR2>=0; VAR1<=VAR2;",
        min_donors = 1,
        percent_donors = 1,
        n = 25,
        n_limit= 3,
        seed = 100,
        outmatching_fields=True,
        mrl = 1.5,
        unit_id= "ident",
        must_match= "VAR2",
        by = "AREA",

        expected_outdata=Path("donorimp/outdata_donorimp02_c.parq").as_posix(),
        expected_outstatus=Path("donorimp/outstatus_donorimp02_c.parq").as_posix(),
        expected_outdonormap=Path("donorimp/outdonormap_donorimp02_c.parq").as_posix(),
        expected_outmatching_fields=Path("donorimp/outmatching_fields_donorimp02_c.parq").as_posix(),
        upcase_columns=True,
        drop_columns="__INDEX_LEVEL_0__",  # should just update the dataset and delete this line
        expected_warning_count=None,
    )

# invoke pytest if this file is executed directly
if __name__ == "__main__":
    banff.testing.run_pytest()
