import pytest
from banff.testing import prorate

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_prorate_a01(prorate_indata_01, prorate_instatus_01):
    #### arrange

    #### act
    prorate(
        # Outlier Parameters
        indata=prorate_indata_01,
        instatus=prorate_instatus_01,
        edits="VA + VB+ VC + VD = TOT1;",
        decimal=0,
        lower_bound=0,
        upper_bound=999,
        modifier="A",

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1,
        msg_list_contains_exact="ERROR: unit_id is mandatory."
    )
