"""Accuracy Tests - Written by Methodology team"""
import pytest
import banff.testing
from pathlib import Path

@pytest.mark.m_auto_pass
def test_meth_massimpu_01():
    banff.testing.massimpu(
        indata=Path("massimp/indata_massimp01.parq").as_posix(),
        min_donors= 2,
        percent_donors= 10,
        unit_id= "IDENT",
        must_impute= "Q1 Q2 Q3 Q4",
        must_match= "total",
        by= "area staff",

        expected_outdata=Path("massimp/outdata_massimp01.parq").as_posix(),
        expected_outstatus=Path("massimp/outstatus_massimp01.parq").as_posix(),
        expected_outdonormap=Path("massimp/outdonormap_massimp01.parq").as_posix(),
        upcase_columns=True,
        expected_warning_count=None,
    )

@pytest.mark.m_auto_pass
def test_meth_massimpu_02a():
    banff.testing.massimpu(
        indata=Path("massimp/indata_massimp02.parq").as_posix(),
        min_donors= 1,
        percent_donors= 1,
        n_limit= 2,
        seed= 100,
        unit_id= "IDENT",
        must_impute= "VAR1",
        must_match= "VAR2",
        by= "AREA",

        expected_outdata=Path("massimp/outdata_massimp02_a.parq").as_posix(),
        expected_outstatus=Path("massimp/outstatus_massimp02_a.parq").as_posix(),
        expected_outdonormap=Path("massimp/outdonormap_massimp02_a.parq").as_posix(),
        upcase_columns=True,
        expected_warning_count=None,
    )

@pytest.mark.m_auto_pass
def test_meth_massimpu_02b():
    banff.testing.massimpu(
        indata=Path("massimp/indata_massimp02.parq").as_posix(),
        min_donors= 1,
        percent_donors= 1,
        mrl= 1.5,
        seed= 100,
        unit_id= "IDENT",
        must_impute= "VAR1",
        must_match= "VAR2",
        by= "AREA",

        expected_outdata=Path("massimp/outdata_massimp02_b.parq").as_posix(),
        expected_outstatus=Path("massimp/outstatus_massimp02_b.parq").as_posix(),
        expected_outdonormap=Path("massimp/outdonormap_massimp02_b.parq").as_posix(),
        upcase_columns=True,
        expected_warning_count=None,
    )

@pytest.mark.m_auto_pass
def test_meth_massimpu_02c():
    banff.testing.massimpu(
        indata=Path("massimp/indata_massimp02.parq").as_posix(),
        min_donors= 1,
        percent_donors= 1,
        n_limit= 3,
        mrl= 1.5,
        seed= 100,
        unit_id= "IDENT",
        must_impute= "VAR1",
        must_match= "VAR2",
        by= "AREA",

        expected_outdata=Path("massimp/outdata_massimp02_c.parq").as_posix(),
        expected_outstatus=Path("massimp/outstatus_massimp02_c.parq").as_posix(),
        expected_outdonormap=Path("massimp/outdonormap_massimp02_c.parq").as_posix(),
        upcase_columns=True,
        expected_warning_count=None,
    )

@pytest.mark.m_auto_pass
def test_meth_massimpu_02d():
    banff.testing.massimpu(
        indata=Path("massimp/indata_massimp02.parq").as_posix(),
        min_donors= 1,
        percent_donors= 1,
        seed= 100,
        unit_id= "IDENT",
        must_impute= "VAR1",
        must_match= "VAR2",
        by= "AREA",

        expected_outdata=Path("massimp/outdata_massimp02_d.parq").as_posix(),
        expected_outstatus=Path("massimp/outstatus_massimp02_d.parq").as_posix(),
        expected_outdonormap=Path("massimp/outdonormap_massimp02_d.parq").as_posix(),
        upcase_columns=True,
        expected_warning_count=None,
    )
# invoke pytest if this file is executed directly
if __name__ == "__main__":
    banff.testing.run_pytest()