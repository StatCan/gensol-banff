import pytest
from banff.testing import massimpu

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_massimpu_k02_a(massimpu_indata_03_char_ident):
    massimpu(
        # Procedure Parameters
        indata=massimpu_indata_03_char_ident,
        min_donors=2,
        percent_donors=10,
        random=True,
        seed=-5,
        unit_id="ident",
        must_impute="Q1 Q2 Q3 Q4",

        # Unit Test Parameters
        rc_should_be_zero=True,
        expected_warning_count=1,
        msg_list_contains=["(value chosen by the system)",
                      "WARNING: The seed value specified is negative and cannot be used. It has been replaced with a generated number."]
    )
