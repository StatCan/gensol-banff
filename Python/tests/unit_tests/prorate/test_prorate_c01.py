import pytest
from banff.testing import prorate

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_prorate_c01_a(prorate_indata_03, prorate_instatus_02):
    prorate(
        # Procedure Parameters
        indata=prorate_indata_03,
        #instatus=prorate_instatus_02,
        edits="VA:I + VB+ VC + VD = TOT1;",
        decimal=0,
        lower_bound=0,
        upper_bound=999,
        modifier="A",
        unit_id="ident",

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1, # original test case only produced 1 error, now proc flags indata and instatus missing "idnt"
        msg_list_contains="ERROR: instatus data set is mandatory: one or more modifiers are ORIGINAL or IMPUTED."
    )


@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_prorate_c01_b(prorate_indata_03, prorate_instatus_02):
    prorate(
        # Procedure Parameters
        indata=prorate_indata_03,
        #instatus=prorate_instatus_02,
        edits="VA:O + VB+ VC + VD = TOT1;",
        decimal=0,
        lower_bound=0,
        upper_bound=999,
        modifier="A",
        unit_id="ident",

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1, # original test case only produced 1 error, now proc flags indata and instatus missing "idnt"
        msg_list_contains="ERROR: instatus data set is mandatory: one or more modifiers are ORIGINAL or IMPUTED."
    )
