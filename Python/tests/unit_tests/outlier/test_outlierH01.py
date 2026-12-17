import pytest
from banff.testing import run_standard_assertions
import os
import banff

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_outlierH01_a(outlier_indata_01, outlier_inhist_01):
    #### arrange
    indata=outlier_indata_01
    indata_hist = outlier_inhist_01

    # arrange assertions
    msg_list_contains       = []
    msg_list_contains_exact = []
    expected_error_count    = None
    expected_warning_count  = None

    expect_zero_rc=False
    expected_error_count    = 1
    expected_warning_count  = 0
    msg_list_contains_exact.append("ERROR: method is mandatory")
    
    #### act
    #Create Banff call
    with banff.logging.capture.PythonLogRedirect(enabled=True, reprint=True) as log_cap:
        try:
            banff_call= banff.outlier(
                indata=indata,
                indata_hist=indata_hist,
                #method="HB",
                mii=3,
                mei=2,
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
def test_outlierH01_b(outlier_indata_01, outlier_inhist_01):
    #### arrange
    indata=outlier_indata_01
    indata_hist = outlier_inhist_01

    # arrange assertions
    msg_list_contains       = []
    msg_list_contains_exact = []
    expected_error_count    = None
    expected_warning_count  = None

    expect_zero_rc=False
    expected_error_count    = 1
    expected_warning_count  = 0
    msg_list_contains_exact.append("ERROR: method is mandatory")
    
    #### act
    #Create Banff call
    with banff.logging.capture.PythonLogRedirect(enabled=True, reprint=True) as log_cap:
        try:
            banff_call= banff.outlier(
                indata=indata,
                indata_hist=indata_hist,
                #method="HB",
                beta_i=1.5,
                beta_e=0.5,
                unit_id="ident",
                var="V1 V2",
                capture=True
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
