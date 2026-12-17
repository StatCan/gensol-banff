import pytest
from banff.testing import outlier

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
# `m__default_var_list` because originally this test case triggered a call to `SetDefaultVarList()`
@pytest.mark.m__default_var_list
def test_outlierA01_a(outlier_indata_01):
    #### arrange

    #### act
    outlier(
        # Outlier Parameters
        indata=outlier_indata_01,
        method="HB",
        mii=3,
        mei=2,
        var="V1 V2",

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1,
        msg_list_contains_exact="ERROR: unit_id statement is mandatory."
    )

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_outlierA01_b(outlier_indata_01, outlier_inhist_01):
    #### arrange
    
    #### act
    #Create Banff call
    outlier(
        # Outlier Parameters
        indata=outlier_indata_01,
        indata_hist=outlier_inhist_01,
        method="HB",
        mii=3,
        mei=2,
        var="V1 V2",

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1,
        msg_list_contains_exact="ERROR: unit_id statement is mandatory."
    )


@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_outlierA01_c(outlier_indata_01, outlier_inhist_01):
    #### arrange
    
    #### act
    #Create Banff call
    outlier(
        # Outlier Parameters
        indata=outlier_indata_01,
        indata_hist=outlier_inhist_01,
        method="sg",
        beta_i=1.5,
        beta_e=0.5,
        var="V1 V2",

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1,
        msg_list_contains_exact="ERROR: unit_id statement is mandatory."
    )