import pytest
from banff.testing import run_standard_assertions
import os
import banff

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
@pytest.mark.m__default_var_list
def test_outlierJ01_a(outlier_indata_01):
    #### arrange
    indata=outlier_indata_01
    indata_hist = None

    # arrange assertions
    msg_list_contains       = []
    msg_list_contains_exact = []
    expected_error_count    = None
    expected_warning_count  = None

    expect_zero_rc=False
    expected_error_count    = 1
    expected_warning_count  = 0
    msg_list_contains_exact.append("ERROR: Invalid mei. The value must be greater than 0")
    
    #### act
    #Create Banff call
    with banff.logging.capture.PythonLogRedirect(enabled=True, reprint=True) as log_cap:
        try:
            banff_call= banff.outlier(
                indata=indata,
                indata_hist=indata_hist,
                method="HB",
                mei=-2,
                accept_negative=True,
                unit_id="ident",
                var="V1 V2",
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


@pytest.mark.m_validated
@pytest.mark.m_auto_pass
@pytest.mark.m__default_var_list
def test_outlierJ01_b(outlier_indata_01):
    #### arrange
    indata=outlier_indata_01
    indata_hist = None

    # arrange assertions
    msg_list_contains       = []
    msg_list_contains_exact = []
    expected_error_count    = None
    expected_warning_count  = None

    expect_zero_rc=False
    expected_error_count    = 1
    expected_warning_count  = 0
    msg_list_contains_exact.append("ERROR: Invalid mei. The value must be greater than 0")
    
    #### act
    #Create Banff call
    with banff.logging.capture.PythonLogRedirect(enabled=True, reprint=True) as log_cap:
        try:
            banff_call= banff.outlier(
                indata=indata,
                indata_hist=indata_hist,
                method="HB",
                mei=0,
                accept_negative=True,
                unit_id="ident",
                var="V1 V2",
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