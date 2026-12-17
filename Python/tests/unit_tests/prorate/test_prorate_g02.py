import pytest
from banff.testing import prorate

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_prorate_g02_a(prorate_indata_03, prorate_instatus_02):
    prorate(
        # Procedure Parameters
        indata=prorate_indata_03,
        instatus=prorate_instatus_02,
        edits="A + VB+ VC + VD = TOT1;",
        decimal=0,
        lower_bound=0,
        upper_bound=999,
        modifier="I",
        unit_id="ident",

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1,
        msg_list_contains="""
ERROR: Prorating edits parser: Looking for 'Variable' but found 
       'Modifier' instead.
       
       Error at or before:
       A + VB+ VC + VD = TOT1;
        ^
       """
    )

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_prorate_g02_b(prorate_indata_03, prorate_instatus_02):
    prorate(
        # Procedure Parameters
        indata=prorate_indata_03,
        instatus=prorate_instatus_02,
        edits="VA + I + VC + VD = TOT1;",
        decimal=0,
        lower_bound=0,
        upper_bound=999,
        modifier="I",
        unit_id="ident",

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1,
        msg_list_contains="""
ERROR: Prorating edits parser: Looking for 'Variable' but found 
       'Modifier' instead.
       
       Error at or before:
       VA + I + VC + VD = TOT1;
             ^
       """
    )

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_prorate_g02_c(prorate_indata_03, prorate_instatus_02):
    prorate(
        # Procedure Parameters
        indata=prorate_indata_03,
        instatus=prorate_instatus_02,
        edits="VA + N + VC + VD = TOT1;",
        decimal=0,
        lower_bound=0,
        upper_bound=999,
        modifier="I",
        unit_id="ident",

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1,
        msg_list_contains="""
ERROR: Prorating edits parser: Looking for 'Variable' but found 
       'Modifier' instead.
       
       Error at or before:
       VA + N + VC + VD = TOT1;
             ^
       """
    )

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_prorate_g02_d(prorate_indata_03, prorate_instatus_02):
    prorate(
        # Procedure Parameters
        indata=prorate_indata_03,
        instatus=prorate_instatus_02,
        edits="VA + VB+ VC + VD = O;",
        decimal=0,
        lower_bound=0,
        upper_bound=999,
        modifier="I",
        unit_id="ident",

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1,
        msg_list_contains="""
ERROR: Prorating edits parser: Looking for 'Variable' but found 
       'Modifier' instead.
       
       Error at or before:
       VA + VB+ VC + VD = O;
                           ^
       """
    )
