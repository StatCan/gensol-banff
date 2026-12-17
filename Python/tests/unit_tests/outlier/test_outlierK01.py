"""Tests the new feature of variable Outlier percentiles."""

import pytest

import banff
from banff.testing import run_standard_assertions


@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_outlierK01_a(outlier_indata_01):
    #### arrange
    indata=outlier_indata_01
    indata_hist = None

    # arrange assertions
    msg_list_contains       = []
    msg_list_contains_exact = []

    expect_zero_rc=False
    expected_error_count    = 2
    msg_list_contains_exact.append("ERROR: The value of lower_p must be less than upper_p")

    #### act
    #Create Banff call
    with banff.logging.capture.PythonLogRedirect(enabled=True, reprint=True) as log_cap:
        try:
            banff_call= banff.outlier(
                indata=indata,
                indata_hist=indata_hist,
                method="HB",
                accept_negative=True,
                unit_id="ident",
                var="V1 V2",
                lower_p=75, # Lower_p cannot be greater than upper_p
                upper_p=25,
                capture=True,
            )
        except banff.exceptions.ProcedureCError as e:
            rc = e.return_code
        else:
            rc = banff_call.rc

    #### assert
    out_act = log_cap.captured_text
    run_standard_assertions(expect_zero_rc=expect_zero_rc, rc=rc, python_log=out_act, expect_error_count=expected_error_count,
                          msg_list_contains=msg_list_contains, msg_list_contains_exact=msg_list_contains_exact,
    )

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_outlierK01_b(outlier_indata_01):
    #### arrange
    indata=outlier_indata_01
    indata_hist = None

    # arrange assertions
    msg_list_contains       = []
    msg_list_contains_exact = []

    expect_zero_rc=False
    expected_error_count    = 2
    msg_list_contains_exact.append("ERROR: The value of lower_p must be less than upper_p")

    #### act
    #Create Banff call
    with banff.logging.capture.PythonLogRedirect(enabled=True, reprint=True) as log_cap:
        try:
            banff_call= banff.outlier(
                indata=indata,
                indata_hist=indata_hist,
                method="HB",
                accept_negative=True,
                unit_id="ident",
                var="V1 V2",
                lower_p=0, # 0 < lower_p < 50 AND 50 < upper_p < 100
                upper_p=100,
                capture=True,
            )
        except banff.exceptions.ProcedureCError as e:
            rc = e.return_code
        else:
            rc = banff_call.rc

    #### assert
    out_act = log_cap.captured_text
    run_standard_assertions(expect_zero_rc=expect_zero_rc, rc=rc, python_log=out_act, expect_error_count=expected_error_count,
                          msg_list_contains=msg_list_contains, msg_list_contains_exact=msg_list_contains_exact,
    )

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_outlierK01_c(outlier_indata_01):
    #### arrange
    indata=outlier_indata_01
    indata_hist = None

    # arrange assertions
    msg_list_contains       = []
    msg_list_contains_exact = []

    expect_zero_rc=False
    expected_error_count    = 2
    msg_list_contains_exact.append("ERROR: The value of lower_p must be less than upper_p")

    #### act
    #Create Banff call
    with banff.logging.capture.PythonLogRedirect(enabled=True, reprint=True) as log_cap:
        try:
            banff_call= banff.outlier(
                indata=indata,
                indata_hist=indata_hist,
                method="HB",
                accept_negative=True,
                unit_id="ident",
                var="V1 V2",
                lower_p=49, # 0 < lower_p < 50 AND 50 < upper_p < 100
                upper_p=50,
                capture=True,
            )
        except banff.exceptions.ProcedureCError as e:
            rc = e.return_code
        else:
            rc = banff_call.rc

    #### assert
    out_act = log_cap.captured_text
    run_standard_assertions(expect_zero_rc=expect_zero_rc, rc=rc, python_log=out_act, expect_error_count=expected_error_count,
                          msg_list_contains=msg_list_contains, msg_list_contains_exact=msg_list_contains_exact,
    )

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_outlierK01_d(outlier_indata_01, outlier_inhist_01):
    """Test that custom outlier percentiles are properly reported in the C log."""
    #### arrange
    indata=outlier_indata_01
    indata_hist = outlier_inhist_01

    # arrange assertions
    msg_list_contains       = []
    msg_list_contains_exact = []

    expect_zero_rc=True
    msg_list_contains_exact.append("Value of percentile P13 : -1.73187")
    msg_list_contains_exact.append("Value of percentile P50 : -0.00238")
    msg_list_contains_exact.append("Value of percentile P82 : 1.88889")

    #### act
    #Create Banff call
    with banff.logging.capture.PythonLogRedirect(enabled=True, reprint=True) as log_cap:
        try:
            banff_call = banff.outlier(
                indata=indata,
                indata_hist=indata_hist,
                method="HB",
                mii=3,
                mei=2,
                unit_id="ident",
                var="V1 V2",
                with_var="V1 V2",
                lower_p=13,
                upper_p=82,
                capture=True,
            )
        except banff.exceptions.ProcedureCError as e:
            rc = e.return_code
        else:
            rc = banff_call.rc

    #### assert
    out_act = log_cap.captured_text
    run_standard_assertions(expect_zero_rc=expect_zero_rc, rc=rc, python_log=out_act,
                          msg_list_contains=msg_list_contains, msg_list_contains_exact=msg_list_contains_exact,
    )