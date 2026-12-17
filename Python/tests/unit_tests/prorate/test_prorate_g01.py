import pytest
from banff.testing import prorate

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_prorate_g01(prorate_indata_03, prorate_instatus_02):
    prorate(
        # Procedure Parameters
        indata=prorate_indata_03,
        instatus=prorate_instatus_02,
        decimal=0,
        lower_bound=0,
        upper_bound=999,
        modifier="I",
        unit_id="ident",

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1,
        msg_list_contains="ERROR: edits is mandatory."
    )
