import pytest
from banff.testing import massimpu

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_massimpu_i02_a(massimpu_indata_03_char_ident):
    massimpu(
        # Procedure Parameters
        indata=massimpu_indata_03_char_ident,
        min_donors=2,
        percent_donors=0,
        unit_id="ident",
        must_impute="Q1 Q2 Q3 Q4",
        must_match="total staff",

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1,
        msg_list_contains="ERROR: Invalid percent_donors. percent_donors must be greater than or equal to 1 and less than 100."
    )

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_massimpu_i02_b(massimpu_indata_03_char_ident):
    massimpu(
        # Procedure Parameters
        indata=massimpu_indata_03_char_ident,
        min_donors=2,
        percent_donors=-5,
        unit_id="ident",
        must_impute="Q1 Q2 Q3 Q4",
        must_match="total staff",

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1,
        msg_list_contains="ERROR: Invalid percent_donors. percent_donors must be greater than or equal to 1 and less than 100."
    )